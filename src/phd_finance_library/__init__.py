"""phd_finance_library — reusable measures for empirical finance replications.

Conventions
-----------
* Every measure carries a `# References:` header listing its source paper(s).
* Every spec choice (estimator, horizon, cluster level, sample screen) is marked
  inline as `# [@cite_key §X.Y]` tying it to the source.
* Wrapping over reimplementing: pyfixest / linearmodels / statsmodels do the
  estimation. This package is glue + finance-specific transforms.
"""
from ._version import __version__

__all__ = ["__version__"]
