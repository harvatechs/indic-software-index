# Governance & Stewardship

## Editorial Independence

- Every listing is evaluated on documented evidence of creation or core technical work in India, regardless of company size, funding, or affiliation.
- There is no paid placement, sponsored ranking, or automatic acceptance.
- Self-submissions are welcome when disclosed, and **must** be reviewed and approved by an independent maintainer with no affiliation to the submitter or product.

## Review Workflow

1. **Duplicate check** — Search existing IDs, aliases, domains, repositories, and open issues.
2. **Evidence review** — Read primary and secondary sources directly per [docs/research-skill.md](docs/research-skill.md). Verify origin, builder attribution, access labels, and status.
3. **Conflict disclosure** — Reviewers with an affiliation must recuse themselves.
4. **Validation & preview** — Run `python -m scripts.validate`, `python -m scripts.build`, `python -m scripts.check`, and `python -m unittest discover -s tests`. Inspect the generated Markdown and exports.
5. **Decision** — Approve, request specific missing facts (`needs-evidence`), mark duplicate, or decline with a clear explanation.

### Standard Reviewer Replies

- **Acceptance**: "Verified against the linked primary and secondary sources. Added to `<category>` under ID `<id>`."
- **Missing evidence**: "Holding under `needs-evidence`. Please provide a primary or independent source establishing `<specific missing claim>` (e.g., engineering team location or license text)."
- **Duplicate**: "Closing as a duplicate of `<existing-id>`. Any new aliases or source links from this submission can be added via a correction PR."
- **Respectful decline**: "Thank you for the submission. This entry falls outside the current scope because `<specific rule>`, so we are unable to list it. If new primary documentation becomes available, you are welcome to reopen or submit an updated request."

## Appeals & Corrections

If a decision overlooks a source or misattributes a project, reply on the issue/PR or open a [correction](.github/ISSUE_TEMPLATE/correct.yml) with the exact passage and URL. Contested origin claims are held out of public exports until independent corroboration is found.

## Retirement & Archiving

- Discontinued software is moved to `status: "discontinued"` with a `status_note` and retirement citation, and rendered in `directory/archive/`.
- Unsafe or recycled domains are removed from active links and replaced with documented historical references.

## Maintenance Cadence

- **Monthly**: Run `python -m scripts.audit_links` to detect broken links, redirects, and stale records.
- **Quarterly**: Review category coverage, regional diversity, and language representation gaps in `docs/coverage.md`.
- **Yearly**: Recheck provenance, ownership changes, and license terms across active entries.
- **Immediate priority**: Ownership changes, withdrawn releases, and contested origin records.

## Proposed Repository Labels

| Label | Description |
| --- | --- |
| `suggestion` | New software or builder candidate |
| `correction` | Fix, rename, merge, or update to an existing record |
| `needs-evidence` | Held pending specific provenance or attribution proof |
| `duplicate` | Matches an existing record or open submission |
| `ready-for-review` | Validation passes and evidence is complete for maintainer check |
| `archive` | Request to retire a discontinued product |
| `broken-link` | External URL failed link audit or moved |
| `good-first-issue` | Scoped task suitable for a first-time contributor |
