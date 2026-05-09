"""Herfindahl-Hirschman index variants."""
# References:
#   - hoberg2025scope : modern scope/scale concentration measures
#   - canonical industry HHI: sum of squared market shares within an industry-year


def hhi(shares):
    """Plain HHI = sum of squared shares. `shares` should sum to 1 within group."""
    return float((shares ** 2).sum())
