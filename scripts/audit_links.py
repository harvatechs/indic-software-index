"""Safe HTTPS link auditor for builder and software source URLs."""

from __future__ import annotations

import argparse
import ipaddress
import socket
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

import requests

from scripts.common import REPO_ROOT, load_json_strict

MAX_REDIRECTS = 5
MAX_RESPONSE_BYTES = 65536
REQUEST_TIMEOUT_SEC = 10.0
MIN_HOST_DELAY_SEC = 0.5


NAT64_PREFIX = ipaddress.IPv6Network("64:ff9b::/96")


def is_public_ip(ip_str: str) -> bool:
    """Return True only for globally routable public IP addresses."""
    try:
        ip_obj = ipaddress.ip_address(ip_str)
    except ValueError:
        return False
    if isinstance(ip_obj, ipaddress.IPv6Address):
        if ip_obj.ipv4_mapped is not None:
            ip_obj = ip_obj.ipv4_mapped
        elif ip_obj in NAT64_PREFIX:
            ip_obj = ipaddress.IPv4Address(int(ip_obj) & 0xFFFFFFFF)
    return ip_obj.is_global and not (
        ip_obj.is_private
        or ip_obj.is_loopback
        or ip_obj.is_link_local
        or ip_obj.is_multicast
        or ip_obj.is_reserved
        or ip_obj.is_unspecified
    )


def validate_destination_url(url: str) -> tuple[bool, str]:
    """Validate scheme is HTTPS and resolved host IPs are all public."""
    parsed = urlparse(url)
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        return False, f"Rejected non-HTTPS or malformed URL: {url!r}"
    if parsed.username or parsed.password:
        return False, "Rejected URL with embedded credentials."

    port = parsed.port or 443
    try:
        infos = socket.getaddrinfo(parsed.hostname, port, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        return False, f"DNS resolution failed for {parsed.hostname}: {exc}"

    if not infos:
        return False, f"No IP addresses resolved for {parsed.hostname}."

    for info in infos:
        ip_addr = info[4][0]
        if not is_public_ip(ip_addr):
            return False, f"Blocked non-public IP {ip_addr} for {parsed.hostname}"
    return True, "ok"


def check_url(
    url: str,
    session: requests.Session,
    last_host_hit: dict[str, float],
) -> dict[str, Any]:
    """Safely audit a single HTTPS URL with bounded size, timeout, and redirect validation."""
    current = url
    redirects: list[str] = []

    for _ in range(MAX_REDIRECTS + 1):
        ok, reason = validate_destination_url(current)
        if not ok:
            return {"url": url, "category": "blocked", "detail": reason, "redirects": redirects}

        host = urlparse(current).hostname or ""
        elapsed = time.monotonic() - last_host_hit.get(host, 0.0)
        if elapsed < MIN_HOST_DELAY_SEC:
            time.sleep(MIN_HOST_DELAY_SEC - elapsed)
        last_host_hit[host] = time.monotonic()

        try:
            resp = session.get(
                current,
                timeout=REQUEST_TIMEOUT_SEC,
                allow_redirects=False,
                stream=True,
                headers={"User-Agent": "IndicSoftwareIndex-LinkAudit/1.0 (+https://github.com/harvatechs/indic-software-index)"},
            )
            # Bound read bytes
            total = 0
            for chunk in resp.iter_content(chunk_size=8192):
                total += len(chunk)
                if total >= MAX_RESPONSE_BYTES:
                    break
            resp.close()
        except requests.Timeout:
            return {"url": url, "category": "transient", "detail": "Request timed out", "redirects": redirects}
        except requests.RequestException as exc:
            return {"url": url, "category": "transient", "detail": str(exc), "redirects": redirects}

        code = resp.status_code
        if code in (301, 302, 303, 307, 308):
            loc = resp.headers.get("Location")
            if not loc:
                return {"url": url, "category": "failed", "detail": f"HTTP {code} without Location", "redirects": redirects}
            next_url = urljoin(current, loc)
            redirects.append(next_url)
            current = next_url
            continue

        if 200 <= code < 300:
            cat = "redirected_ok" if redirects else "ok"
            return {"url": url, "category": cat, "detail": f"HTTP {code}", "redirects": redirects}
        if code == 403:
            return {"url": url, "category": "http_403", "detail": "HTTP 403 Forbidden", "redirects": redirects}
        if code == 429:
            return {"url": url, "category": "http_429", "detail": "HTTP 429 Rate Limited", "redirects": redirects}
        if 500 <= code < 600:
            return {"url": url, "category": "transient", "detail": f"HTTP {code}", "redirects": redirects}
        return {"url": url, "category": "failed", "detail": f"HTTP {code}", "redirects": redirects}

    return {"url": url, "category": "failed", "detail": "Too many redirects", "redirects": redirects}


def collect_urls(data_dir: Path) -> list[str]:
    urls: set[str] = set()
    for folder in ("builders", "software"):
        d = data_dir / folder
        if not d.exists():
            continue
        for p in sorted(d.glob("*.json")):
            rec = load_json_strict(p)
            urls.add(rec["homepage"])
            for field in ("repository", "model_card", "docs"):
                if field in rec:
                    urls.add(rec[field])
            if "upstream" in rec and "url" in rec["upstream"]:
                urls.add(rec["upstream"]["url"])
            for src in rec.get("sources", []):
                urls.add(src["url"])
    return sorted(urls)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit external HTTPS links in data/.")
    parser.add_argument("--data-dir", type=Path, default=REPO_ROOT / "data")
    parser.add_argument("--dry-run", action="store_true", help="Only validate URLs and DNS without HTTP requests.")
    args = parser.parse_args(argv)

    urls = collect_urls(args.data_dir)
    if args.dry_run:
        blocked = 0
        for u in urls:
            ok, reason = validate_destination_url(u)
            if not ok:
                print(f"[BLOCKED] {u}: {reason}")
                blocked += 1
        print(f"Dry-run checked {len(urls)} URLs: {blocked} blocked.")
        return 1 if blocked else 0

    session = requests.Session()
    last_host_hit: dict[str, float] = {}
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for u in urls:
        res = check_url(u, session, last_host_hit)
        grouped[res["category"]].append(res)

    for cat in ("ok", "redirected_ok", "http_403", "http_429", "transient", "blocked", "failed"):
        items = grouped[cat]
        print(f"{cat}: {len(items)}")
        if cat != "ok":
            for item in items:
                extra = f" -> {item['redirects'][-1]}" if item["redirects"] else ""
                print(f"  - {item['url']} ({item['detail']}){extra}")

    return 1 if (grouped["failed"] or grouped["blocked"]) else 0


if __name__ == "__main__":
    sys.exit(main())
