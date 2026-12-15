# Eligibility & Methodology

## Editorial North Star

A nation's technology reveals its identity to the world. The Indic Software Index documents software created or co-developed in India — across companies, independent makers, research labs, communities, and public institutions.

We use **"indigenous"** solely to mean documented creation in India. We never infer ethnicity, citizenship, ownership, independence from foreign dependencies, or government endorsement on that basis.

## Inclusion & Scope Policy

| Situation | Editorial decision |
| --- | --- |
| Original product or core technical work clearly attributed to a team in India | Include with an explicit evidence note and >= 2 distinct URLs. |
| Multinational or distributed team | Include the specific artifact if central India-based authorship is documented (`co-developed-in-india`). |
| Indian founder abroad, `.in` domain, Indian office, India-only market, or hosting alone | Hold until product-specific development evidence exists. |
| Acquired product or team that moved overseas | Preserve original attribution; record `current_owner` separately with provenance. |
| Fork, fine-tune, wrapper, or distribution | Require documented technical contribution in India, named `upstream`, and a clear description of the delta. |
| AI provider, API, assistant, and model | Create one builder record; count independently documented artifacts separately. |
| Public digital infrastructure | Distinguish specifications/networks from runnable software; count software only. |
| Closed product, paid service, or research prototype | Eligible if identifiable and documented; label access and status honestly. |
| Discontinued product | Preserve sourced history in `directory/archive/README.md`; replace recycled/unsafe links. |
| Uncertain lead | Keep `status: "uncertain"` out of public exports, collections, and totals. |

## Evidence Standard

- Every software record requires at least **two distinct source URLs**, including at least **one primary source**, collectively supporting `identity`, `function`, and `origin`.
- Same-publisher URLs do not count as independent corroboration and are flagged as thin evidence.
- Access labels (`open-source`, `source-available`, `proprietary`) and AI model weights (`open`, `gated`, `unavailable`) require explicit verifying sources.
- Records are sorted deterministically by case-folded display name, then `id`.
