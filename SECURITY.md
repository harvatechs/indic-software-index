# Security Policy

## Scope

This policy covers security vulnerabilities in the repository's build scripts, validation tooling, GitHub Actions workflows, and generated exports (for example: formula injection in CSV exports, path traversal in data loaders, or unsafe URL handling in link audits).

Content disputes, attribution corrections, broken external links, and listing requests are **not** security vulnerabilities — use the [Suggest](.github/ISSUE_TEMPLATE/suggest.yml) or [Correct](.github/ISSUE_TEMPLATE/correct.yml) issue forms instead.

## Reporting a Vulnerability

- **Do not** open a public GitHub issue for security vulnerabilities.
- Report vulnerabilities privately using **GitHub Private Vulnerability Reporting** on `harvatechs/indic-software-index` once enabled by the repository owner (see [docs/launch.md](docs/launch.md)).
- No personal maintainer email address is published here; if private vulnerability reporting is not yet active on the repository, contact the repository owner through GitHub's official security contact flow before disclosing details publicly.

## Response Expectations

Maintainers will acknowledge valid reports, assess impact on the static build and CI pipelines, and coordinate a fix before public disclosure.
