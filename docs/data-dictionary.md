# Data Dictionary & Schema Reference

## Schema Version & Migration Policy

Current schema version: **`1.0.0`** (JSON Schema 2020-12 in `schemas/`).

- **Patch (`1.0.x`)**: Clarifications or non-breaking additions to controlled vocabulary descriptions.
- **Minor (`1.x.0`)**: New optional fields or enum values that remain backward-compatible with existing records.
- **Major (`x.0.0`)**: Breaking changes to required fields or types, accompanied by a documented migration script and fixture updates.

## Source Files (`data/`)

- `data/taxonomy.json`: Controlled categories, documented platform keys, and normalized tag definitions.
- `data/builders/<id>.json`: One maker per file (`company`, `independent`, `lab`, `community`, `public`).
- `data/software/<id>.json`: One software artifact per file. Uncertain entries (`status: "uncertain"`) are excluded from `dist/` and `directory/`.

## Export Files (`dist/`)

- `dist/index.json`: Complete validated public export containing `schema_version`, `latest_reviewed_on`, `counts`, `taxonomy`, `builders`, and `software` (exact unescaped JSON values).
- `dist/software.csv`: Flat table of public software records. Multi-value arrays (`aliases`, `builder_ids`, `platforms`, `languages`, `tags`) are encoded as semicolon-delimited (`;`) strings. Leading formula characters (`=`, `+`, `-`, `@`, `\t`, `\r`) are prefixed with `'` to prevent spreadsheet formula injection.
- `dist/builders.csv`: Flat table of public builders referenced by at least one public software record.
- `dist/sources.csv`: Normalized citation table joined via `owner_type` (`builder` or `software`) and `owner_id`.

## Example Query (Python)

Filter open-source software in `developer-tools` and join builder names from `dist/index.json`:

```python
import json
from pathlib import Path

data = json.loads(Path("dist/index.json").read_text(encoding="utf-8"))
builders = {b["id"]: b["name"] for b in data["builders"]}

matches = [
    (s["name"], [builders[bid] for bid in s["builder_ids"]], s["access"]["license"])
    for s in data["software"]
    if s["category"] == "developer-tools" and s["access"]["code"] == "open-source"
]
print(matches)
```
