# Coverage & Research Log

This public aggregate log summarizes current category coverage, known gaps, and next research batches. Individual unverified leads are kept out of public exports in a local git-ignored working ledger (`working-ledger.csv`).

## Launch Coverage (Checked 2026-12-15)

- **131 verified public software records** across **100 builders** and **all 20 taxonomy categories**, exceeding the launch ambition of 100 entries across 15+ categories.
- **Builder mix**: Companies, Independent Makers, Research Labs (IIT Madras, IIT Bombay, IIT Hyderabad, Amrita, ICRISAT), Communities (EkStep Foundation, Namma Yatri, Garuda Linux, SMC), and Public Institutions (C-DAC, NIC, NPCI, NeGD, CRIS, DRDO, ISRO/NRSC/SAC, IMD, UIDAI, Bhashini).
- **Access mix**: Open-source, open-weight AI models, source-available, proprietary, and historical/discontinued entries, each gated by explicit license/weight provenance.

## Held Candidates (Excluded from Public Exports)

1. **`hear2read-ng-nvda`** (`hear2read`): Held pending primary or secondary source explicitly documenting India-based engineering origin (existing sources establish function and Apache-2.0 license only).
2. **`instamojo`** (`instamojo`): Held pending a clean HTTPS-only official URL (current homepage redirects to `http://www.instamojo.com/dashboard`).

## Known Gaps & Next Research Batches

1. **Corroboration**: Resolve thin-evidence warnings where all sources currently share a single publisher (such as `sarvam-105b`).
2. **Regional & Tier-2/3 representation**: Continue expanding state e-governance apps, cooperative banking tools, and regional-language desktop/mobile utilities.
3. **Access provenance**: Verify explicit license terms for entries currently marked `access.code = "unknown"` where primary pages did not state a license.

## Example Working Ledger Row

```csv
candidate,category,decision,evidence_urls,missing_claim,queries_tried,next_action,review_date
Example App,utilities,hold,https://example.org/app,Engineering team location in India,"\"Example App\" \"developed in India\"",Find primary engineering post,2026-12-15
```
