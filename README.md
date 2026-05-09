# phd-finance-library

Reusable empirical finance research utilities. Sibling repo of [phd-finance-replications](https://github.com/lszeray/phd-finance-replications).

## Install

```
pip install git+https://github.com/lszeray/phd-finance-library.git@v0.1.0
```

## Scope

* `measures/` — finance-specific transforms (BPS price informativeness, HHI variants, optimal-distinctiveness scores, Hoberg-Phillips text industries).
* `io/wrds_loaders.py` — thin WRDS pull wrappers (caller manages connection).
* `_deprecated/` — alias graveyard for promoted functions (one minor-version cycle).

This package is **glue + finance-specific transforms**, not a stats reimplementation. Estimation is delegated to `pyfixest`, `linearmodels`, `statsmodels`.

## Conventions

Every committed file carries:
- A `# References:` header listing every cite_key it draws on.
- Inline `# [@cite_key §X]` comments at every spec choice (estimator, horizon, sample screen, cluster level).

cite_keys live in [phd-finance-replications/references/references.yaml](https://github.com/lszeray/phd-finance-replications/blob/main/references/references.yaml).

## Backward compatibility

* Library uses semver. Replications pin a specific version in their `cite_key_pin.txt`.
* Promotion of a function from a replication's `lib_local.py` keeps an alias in `_deprecated/` for one minor cycle.
* PRs labeled `bump:` trigger a CI workflow that reruns every replication's `*_smoke.ipynb` against committed fixtures. Merge is blocked on any failure.
