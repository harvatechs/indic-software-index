<div align="center">

![Indic Software Index](assets/isi-banner.png)

# Indic Software Index

**Discover software built in India.**

</div>

A nation reveals something of itself in the technology it creates. You can hear it in the languages a speech model understands and see it in the tools a shopkeeper uses to close the day's books. This community index traces those tools back to the people and teams who built them in India.

[Browse Directory](directory/README.md) · [Explore Builders](directory/builders/README.md) · [Collections](collections/README.md) · [Ecosystem Gaps](https://github.com/harvatechs/indic-software-index/issues) · [Download Data](dist/index.json) · [Suggest an Entry](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml)

We welcome independent makers, labs, public institutions and companies. Every listing links to primary or independent evidence of where the work happened. This is a growing, mixed-access directory — see [Eligibility & Methodology](docs/methodology.md) for inclusion rules.

{{STATS_LINE}}

---

## Contents

{{TOC_BLOCK}}

> **Reading a listing:** Each entry links to the official product homepage, its [Builder](directory/builders/README.md), an **Origin** source documenting India-based development, and a **Details** page with full citations, platforms, supported languages, and license provenance. Verified access labels (`open-source`, `open-weights`, `source-available`, `proprietary`) are shown only when supported by an explicit source.

## Why We Track Ecosystem Gaps

Historically, many of humanity's fastest technological leaps—from vehicles and aviation during the World Wars to modern frontier AI models and robotics—were funded and shaped around geopolitics, defence, and conflict rather than everyday human well-being.

We believe technology can be built differently: **innovation for mankind**.

Alongside cataloging what India has already built, this repository maintains **[20 category-by-category Gap & Backlog Issues](https://github.com/harvatechs/indic-software-index/issues)** for policymakers, researchers, founders, and open-source contributors. Each issue documents both:

- **Structural ecosystem gaps** — areas where India currently lacks a strong, widely adopted indigenous product (such as an active microblogging/social network, open-source desktop office suites, indigenous web browsers, game engines, or open-source clinical/CAD tools).
- **Held or unindexed software** — promising projects awaiting primary engineering evidence or deeper corroboration.

By making these technological blind spots visible in the open, we invite builders and institutions to direct talent and public investment toward software that serves people first—across languages, classrooms, clinics, farms, and small businesses.

## Highlights Across Sectors

{{FEATURED_LIST}}

---

## Software by Category

{{CATEGORY_SECTIONS}}

---

## Curated Collections

{{COLLECTION_LIST}}

## Historical Archive

Discontinued or retired software is preserved separately with retirement citations in the [Historical Archive](directory/archive/README.md) (`{{ARCHIVE_COUNT}}` entries).

## Open Data & Exports

All public records are exported deterministically in machine-readable formats ([Data Dictionary](docs/data-dictionary.md)):

- [`dist/index.json`](dist/index.json) — Complete validated export with taxonomy, builders, software, and sources
- [`dist/software.csv`](dist/software.csv) — Flat software table
- [`dist/builders.csv`](dist/builders.csv) — Flat builders table
- [`dist/sources.csv`](dist/sources.csv) — Normalized citation table

## Contributing

Know software built in India that we missed, or spotted an attribution error?

- **No-code submission:** [Suggest Software](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml) · [Request a Correction](https://github.com/harvatechs/indic-software-index/issues/new?template=correct.yml)
- **Pull requests:** Read the [Contributing Guide](CONTRIBUTING.md) and [Research Skill](docs/research-skill.md), edit `data/`, and run `python -m scripts.validate`, `python -m scripts.build`, and `python -m scripts.check`.

## License

Released under the [MIT License](LICENSE). Third-party software, trademarks, source texts, and AI model weights referenced in this directory remain the property of their respective owners.
