# Enterprise Data Serving

Independent synthetic banking analytics portfolio. All records are invented.

## Quick start (Python 3.11+)
```sh
python -m unittest -v
python local_pipeline.py
```
Exports CSV, SQLite and JSON metrics in output/. SQL marts cover portfolio, segments, DPD buckets and origination cohorts. Cohorts are not historical snapshots. PAR30 and PAR90 are exposure-weighted outstanding principal ratios for DPD >=30 and >=90.

## Optional dbt path
```sh
python -m pip install -r requirements.txt
python generate.py
dbt build --profiles-dir .
```
DuckDB adapter; the dbt path is not yet integration-tested here.

Companion projects: [Infrastructure](https://github.com/Danny2501-python/enterprise-data-infrastructure) · [DataOps](https://github.com/Danny2501-python/enterprise-data-ops).
