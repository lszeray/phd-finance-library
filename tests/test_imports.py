"""Smoke imports — every public module must be importable."""
import importlib

MODULES = [
    "phd_finance_library",
    "phd_finance_library.measures.price_informativeness",
    "phd_finance_library.measures.hhi",
    "phd_finance_library.measures.distinctiveness",
    "phd_finance_library.measures.hoberg_phillips",
    "phd_finance_library.io.wrds_loaders",
]


def test_imports():
    for m in MODULES:
        importlib.import_module(m)


def test_version():
    import phd_finance_library
    assert phd_finance_library.__version__
