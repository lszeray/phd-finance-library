# Changelog

## v0.1.0 — Initial scaffold

- Empty `measures/` stubs (price_informativeness, hhi, distinctiveness, hoberg_phillips).
- WRDS pull helpers in `io/wrds_loaders.py`.
- CI: pytest on every push.
- Smoke-rerun CI on `bump:` labeled PRs (re-runs every replication's `*_smoke.ipynb` against committed fixtures).
- Full-rerun CI via `workflow_dispatch` on self-hosted runner before tagging.
