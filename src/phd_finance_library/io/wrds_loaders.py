"""Thin wrappers around common WRDS pulls used across replications.

Connection management is the caller's responsibility — pass a `wrds.Connection`.
This module only contains pull helpers, not credentials.
"""
# References:
#   - wrds package https://github.com/wharton/wrds


def crsp_msf(conn, start: str, end: str, common_only: bool = True):
    """Pull CRSP monthly stock file. `common_only=True` filters shrcd in (10, 11)."""
    where = f"date BETWEEN '{start}' AND '{end}'"
    if common_only:
        where += " AND shrcd IN (10, 11)"  # [@bai2016price §_] common stock screen
    return conn.raw_sql(f"SELECT permno, date, prc, ret, shrout, vol FROM crsp.msf WHERE {where}")


def comp_funda(conn, start: str, end: str, ex_fin_util: bool = True):
    """Pull Compustat funda. `ex_fin_util=True` excludes financials and utilities."""
    where = (
        f"datadate BETWEEN '{start}' AND '{end}' "
        "AND indfmt='INDL' AND datafmt='STD' AND popsrc='D' AND consol='C'"
    )
    if ex_fin_util:
        where += " AND (sic NOT BETWEEN 6000 AND 6999) AND (sic NOT BETWEEN 4900 AND 4999)"
    return conn.raw_sql(
        f"SELECT gvkey, datadate, fyear, at, sale, ib, ni, ceq, sic FROM comp.funda WHERE {where}"
    )
