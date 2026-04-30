"""Aggregate disclosed-salary postings into a salary-band table.

Source: any feed of job postings with disclosed comp ranges. The apply/
pipeline's verified_alive_catalog is one source. Public web scrapes
(Google Jobs, Indeed) are others.

This module focuses on the AGGREGATION + LICENSE-PACKAGING. The data
ingestion is a separate concern.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any

import pandas as pd


@dataclass
class SalaryRecord:
    role_family: str
    role_title: str
    seniority: str          # IC | Manager | Director | VP | C-suite
    state: str
    metro: str | None
    salary_min_usd: int
    salary_max_usd: int
    base_or_total: str       # base | total | unknown
    company_size_band: str | None
    posting_date: str
    source: str


def aggregate(records: list[SalaryRecord]) -> pd.DataFrame:
    """Group by (role_family, seniority, state, company_size_band).

    For each group: count, p25/median/p75 of salary_min and salary_max.
    """
    if not records:
        return pd.DataFrame()
    df = pd.DataFrame([asdict(r) for r in records])
    g = df.groupby(["role_family", "seniority", "state", "company_size_band"], dropna=False)

    out = g.agg(
        n=("role_title", "count"),
        min_p25=("salary_min_usd", lambda s: int(s.quantile(0.25))),
        min_median=("salary_min_usd", lambda s: int(s.quantile(0.5))),
        min_p75=("salary_min_usd", lambda s: int(s.quantile(0.75))),
        max_p25=("salary_max_usd", lambda s: int(s.quantile(0.25))),
        max_median=("salary_max_usd", lambda s: int(s.quantile(0.5))),
        max_p75=("salary_max_usd", lambda s: int(s.quantile(0.75))),
    ).reset_index()

    return out
