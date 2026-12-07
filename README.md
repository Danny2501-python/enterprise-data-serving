<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/project-cover-static.svg">
  <img src="assets/project-cover-motion.svg" alt="Data Serving — animated isometric data platform scene" width="100%">
</picture>

[View full animated cover](assets/project-cover-motion.svg?raw=true)

![Python](https://img.shields.io/badge/Python-7c3aed?style=for-the-badge) ![dbt](https://img.shields.io/badge/dbt-7c3aed?style=for-the-badge) ![DuckDB](https://img.shields.io/badge/DuckDB-7c3aed?style=for-the-badge) ![SQLite](https://img.shields.io/badge/SQLite-7c3aed?style=for-the-badge) ![SQL](https://img.shields.io/badge/SQL-7c3aed?style=for-the-badge)

**Independent portfolio laboratory · Synthetic lending data · MVP**

[Infrastructure](https://github.com/Danny2501-python/enterprise-data-infrastructure) · [Data Serving](https://github.com/Danny2501-python/enterprise-data-serving) · [DataOps](https://github.com/Danny2501-python/enterprise-data-ops)

</div>

## Portfolio Edition / Historical customer dimensions

The independent [warehouse example](warehouse.py) implements SCD Type 2 with half-open validity intervals, idempotent event replay, late-arriving events and rollback on conflicting events.

```sh
python warehouse.py
python -m unittest -v
```

Local review candidate: six unit tests passed. The historical dimension example is separate from the lending snapshot marts.

## 01 / Analytics overview

A synthetic banking portfolio with deterministic loan generation, SQL transformations, risk metrics and reconciliation. All records are invented.

| Default input | Data marts | Local unit test cases |
| :---: | :---: | :---: |
| **5,000 loans** | **4 views** | **3** |
| Configurable synthetic rows | Portfolio, segment, DPD, origination cohort | Reconciliation, repeatability, constraints |

## 02 / Architecture

```mermaid
flowchart LR
  G[Python generator] --> C[Synthetic CSV]
  C --> S[SQLite loans]
  S --> M[SQL marts]
  M --> Q[Reconciliation]
  Q --> O[JSON metrics]
  C -. optional .-> D[DuckDB / dbt]
  D --> T[Staging and mart tests]
```

## 03 / Metric contracts

| KPI | Definition |
| :--- | :--- |
| Outstanding principal | Sum of remaining synthetic principal in VND |
| Customer count | Distinct customer IDs in the relevant scope |
| PAR30 | Principal with DPD >= 30 / total principal × 100 |
| PAR90 | Principal with DPD >= 90 / total principal × 100 |
| DPD distribution | Loan count and exposure by delinquency bucket |
| Origination cohort | Exposure grouped by origination month; not historical snapshots |

## 04 / Quick start

Python 3.11+; no external packages for the SQLite path.

```sh
python -m unittest -v
python local_pipeline.py --rows 5000
```

Outputs: `output/loans.csv`, `output/portfolio.sqlite`, `output/metrics.json`.

Optional dbt path (not integration-tested here):

```sh
python -m pip install -r requirements.txt
python generate.py
dbt build --profiles-dir .
```

## 05 / Repository map

| Path | Purpose |
| :--- | :--- |
| [generate.py](generate.py) | Deterministic synthetic data |
| [local_pipeline.py](local_pipeline.py) | Local build and reconciliation |
| [sql/marts.sql](sql/marts.sql) | Portfolio, segment, DPD and cohort views |
| [models/](models/) | dbt staging and mart |
| [tests/](tests/) | dbt balance checks |
| [test_pipeline.py](test_pipeline.py) | Local unit tests |

## 06 / Roadmap & verification

- [x] Local pipeline and unit test definitions
- [x] dbt models and CI workflow
- [ ] Verify current CI/dbt integration results
- [ ] Historical snapshots, incremental transformations and dimensional model
- [ ] Power BI dashboard

---

*Personal demonstration project. No employer source code, credentials or private data.*
