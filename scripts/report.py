"""Generate coverage and inventory summary report from validated data."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

from scripts.common import REPO_ROOT
from scripts.validate import validate_repository


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report counts by category, kind, and access.")
    parser.add_argument("--data-dir", type=Path, default=REPO_ROOT / "data")
    args = parser.parse_args(argv)

    issues, loaded = validate_repository(data_dir=args.data_dir)
    errors = [i for i in issues if i.level == "ERROR"]
    if errors:
        for e in errors:
            print(e.format(), file=sys.stderr)
        return 1

    sw = [r for r in loaded["software"].values() if r["status"] != "uncertain"]
    by_cat = Counter(r["category"] for r in sw)
    by_kind = Counter(r["kind"] for r in sw)
    by_access = Counter(r["access"]["code"] for r in sw)

    print(f"Public software: {len(sw)} | Builders: {len(loaded['builders'])}")
    print("\nBy category:")
    for cat in loaded["taxonomy"]["categories"]:
        slug = cat["slug"]
        print(f"  {slug}: {by_cat.get(slug, 0)}")
    print("\nBy kind:")
    for k, v in sorted(by_kind.items()):
        print(f"  {k}: {v}")
    print("\nBy code access:")
    for k, v in sorted(by_access.items()):
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
