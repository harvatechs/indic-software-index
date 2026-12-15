# Launch & GitHub Configuration Checklist

> **Note:** No remote pushes, GitHub issues, or repository settings have been altered remotely. The repository owner should review and apply these settings on `harvatechs/indic-software-index`.

## Repository Metadata

- **Remote:** `https://github.com/harvatechs/indic-software-index.git`
- **About Description** (verbatim):
  > A curated database of indigenous software, apps, AI models, and developer tools built in India showcasing a nation's identity through its technology.
- **Topics** (in order):
  `awesome`, `awesome-list`, `made-in-india`, `india`, `bharat`, `open-source`, `software-directory`, `indigenous-tech`
- **License:** [MIT License](../LICENSE) (committed at repository root; third-party software, marks, and model weights remain excluded).

## Push & Branch Protection

1. Push the local `main` branch when ready:
   ```sh
   git push -u origin main
   ```
2. Enable **Private Vulnerability Reporting** under *Settings -> Code security and analysis* (referenced by `SECURITY.md`).
3. Protect `main`:
   - Require pull request reviews before merging.
   - Require status checks to pass: `Offline CI / validate-and-test`.
   - Do not allow bypassing branch protection without maintainer review.
4. Keep `Link Audit` (`.github/workflows/link-audit.yml`) running on schedule (`1st of each month`) and manual `workflow_dispatch` on `main`.

## Labels to Create

Create the labels documented in [`GOVERNANCE.md`](../GOVERNANCE.md):
`suggestion`, `correction`, `needs-evidence`, `duplicate`, `ready-for-review`, `archive`, `broken-link`, `good-first-issue`.
