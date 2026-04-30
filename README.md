# salary-data-license

Salary intelligence dataset packager. Aggregates disclosed-comp job
postings into licensable bands by (role × seniority × state × company
size). Sells to HR / talent platforms / VCs.

## Pricing

- **Snapshot license** $5-25K (one-time, one quarter)
- **Subscription license** $1-5K/mo (refreshed monthly)
- **API license** $10-50K/yr per buyer
- **Co-branded report** $25K+ (we generate a "State of X Compensation 2026" report
  jointly with a buyer who wants the marketing equity)

This pairs with `job-intel-dashboard` (#46) and `ats-fingerprint-intel`
(#18) — three monetizations of the same data exhaust from the apply/
pipeline.

## Run

```powershell
cd C:\openclaw-products\salary-data-license
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

# Records JSONL: one record per row; schema = SalaryRecord
salary rollup raw-records.jsonl \
   --out-csv bands-2026q2.csv \
   --out-parquet bands-2026q2.parquet
```

## Roadmap
- [ ] Year-over-year delta calculation
- [ ] Quintile bands (currently only quartiles)
- [ ] Cost-of-living-adjusted bands per metro
- [ ] Industry breakdown (currently grouped only by role family)
- [ ] Web dashboard (subscription tier)
