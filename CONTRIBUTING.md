# Help document software built in India

Know a project we missed? [Suggest software](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml) or [request a correction](https://github.com/harvatechs/indic-software-index/issues/new?template=correct.yml). You can submit a lead even if one source is missing. Tell us what remains uncertain. Please keep private information and security reports out of public issues.

## Submit a pull request

1. Search the directory and open issues for current and former names. Check the [research guide](docs/research-skill.md).
2. Fork the repository and create a branch such as `add/product-name`. For a new product copy the closest record in `data/software/`. Keep one JSON file per ID. Reuse the builder ID, or add a documented builder in `data/builders/` in the same change.
3. Write a short sentence describing a real task. Link an official product page and a distinct source supporting development in India. State exactly what the team created. Disclose affiliation in the PR. A free app can have unknown licensing.
4. For a correction, preserve the ID. Add aliases for renames. For retirement, cite a notice and preserve the historical record.
5. Follow the setup instructions in README. Run:
   ```sh
   python -m scripts.validate
   python -m scripts.build
   python -m scripts.check
   python -m unittest discover -s tests
   ```
   Inspect the diff and include generated changes. Never edit generated pages (`README.md`, `directory/`, `collections/`, `dist/`) by hand.
6. Open a focused PR and fill in the [PR template](.github/PULL_REQUEST_TEMPLATE.md). Keep unrelated bulk submissions separate. If local setup is a barrier, use the issue form.

An independent reviewer checks attribution, wording and links. Missing evidence keeps a suggestion open for research. If a decision overlooks a source, reply with the relevant passage and link. A listing records provenance and does not endorse the product.

## Common workflows

- **Add a product for an existing builder**: Create `data/software/<product-id>.json` referencing the existing `builder_ids` entry.
- **Add a new builder and product**: Create `data/builders/<builder-id>.json` with at least one official identity source, and `data/software/<product-id>.json` referencing `<builder-id>`.
- **Correct or rename a listing**: Edit the existing JSON file, keep `id` unchanged, add former names to `aliases` or `previous_names`, update `reviewed_on`, and add the supporting source.
- **Archive a discontinued product**: Set `status` to `"discontinued"`, add a `status_note` and retirement source, and replace any unsafe/recycled URLs with historical documentation.

## Worked example (synthetic fixture)

Below is a minimal fixture diff showing how a new software entry is structured (do not copy synthetic URLs into live data):

```diff
--- /dev/null
+++ b/data/software/example-cli.json
@@ -0,0 +1,41 @@
+{
+  "id": "example-cli",
+  "name": "Example CLI",
+  "aliases": [],
+  "kind": "cli",
+  "homepage": "https://example.org/example-cli",
+  "summary": "Format regional text files from the command line.",
+  "builder_ids": [
+    "example-lab"
+  ],
+  "category": "utilities",
+  "tags": [
+    "cli"
+  ],
+  "status": "available",
+  "origin": {
+    "basis": "created-in-india",
+    "note": "Built by Example Lab in Bengaluru as documented in the release announcement.",
+    "source_ids": [
+      "origin"
+    ]
+  },
+  "access": {
+    "code": "open-source",
+    "weights": "not-applicable",
+    "license": "MIT"
+  },
+  "platforms": [
+    "linux",
+    "windows"
+  ],
+  "languages": [
+    "en"
+  ],
+  "reviewed_on": "2026-12-15",
+  "sources": [
+    {
+      "id": "product",
+      "url": "https://example.org/example-cli",
+      "publisher": "Example Lab",
+      "type": "primary",
+      "checked_on": "2026-12-15",
+      "claims": ["identity", "function", "status", "license"],
+      "note": "Official repository and MIT LICENSE file."
+    },
+    {
+      "id": "origin",
+      "url": "https://news.example.org/example-cli-bengaluru",
+      "publisher": "Example News",
+      "type": "secondary",
+      "checked_on": "2026-12-15",
+      "claims": ["origin"],
+      "note": "Independent report on the Bengaluru engineering team."
+    }
+  ]
+}
```
