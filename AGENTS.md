# AGENTS.md — Maintainer & Agent Instructions

## Core Rules

1. **Never fabricate** software entries, builder records, source URLs, dates, or verification results.
2. **Never edit generated files by hand.** Edit source records in `data/` or templates in `templates/`, then regenerate.
   - Generated paths: `README.md`, `directory/`, `collections/`, `dist/`.
3. **Follow the research procedure** in [`docs/research-skill.md`](docs/research-skill.md) for every new candidate, correction, rename, or archive.
4. **Conform to schemas** in [`schemas/`](schemas/) (`builder.schema.json`, `software.schema.json`, `taxonomy.schema.json`).
   - Use UTF-8, 2-space indentation, final newline, stable key order, and no duplicate JSON keys.
   - Keep `id` lowercase ASCII kebab-case, matching `<id>.json`.

## Commands

```sh
python -m scripts.validate
python -m scripts.build
python -m scripts.check
python -m unittest discover -s tests
python -m scripts.audit_links
```

## Invariants

- Every public builder must have at least one qualifying software record (no orphan builders).
- Every software record must have `>= 2` distinct source URLs (including `>= 1` primary source) covering `identity`, `function`, and `origin`.
- Same-publisher URLs do not count as independent corroboration.
- `reviewed_on` dates must be valid ISO calendar dates (`YYYY-MM-DD`), not in the future, and `>= max(source.checked_on)`.
- Records with `status: "uncertain"` are excluded from public exports, collections, and directory totals.
- Discontinued products (`status: "discontinued"`) are rendered in `directory/archive/`, never mixed into active listings.
