"""Bai-Philippon-Savov price informativeness."""
# References:
#   - bai2016price : "Have Financial Markets Become More Informative?" JFE 2016

# Stub. Real implementation lands in v0.2.0 after the bai2016price pilot in Phase 1
# verifies the spec end-to-end (sample screens, deflator, FE, clustering).


def compute_price_informativeness(panel, horizon: int = 3):
    """Return per-year price-informativeness coefficients.

    Spec [@bai2016price §II.A, eq. 2]: regress log(E_{t+h}/A_t) on log(M_t/A_t)
    cross-sectionally each year, then collect the slope coefficients.
    Default horizon h=3 follows [@bai2016price] Table 2.
    """
    raise NotImplementedError("v0.2.0 — promoted from replications/bai2016price/lib_local.py.")
