# Transportation Network Operations Analytics

End-to-end Analytics Engineering project on US flight operations data
(BTS Airline On-Time Performance, 24 months, ~13M rows).

## Goals
- ELT on cloud: Python → BigQuery → dbt
- Root cause analysis for operational KPIs (on-time performance, delay causes)
- A/B test design for an operational change

## Tech stack
Python · Google BigQuery · dbt · Power BI · Git


## Status
Week 1 – Tooling, cloud setup & data exploration

Week 2  Extract & Load: Python pipeline → BigQuery

## Early findings (September 2026, 1 month sample)
- On-time rate: 77.1% of completed flights; cancellation rate: 0.85%.
- Late-arriving aircraft is the largest delay cause (40.9% of delay minutes), ahead of carrier (29.6%) and NAS (24.6%).
- On-time rate drops through the day, from 92.3% (early morning) to 65.5% (19:00–19:59), consistent with delay propagation.

Details: [docs/week1_exploration.md](docs/week1_exploration.md)

## Ingestion pipeline (Week 2)

| Script | Purpose |
|---|---|
| `ingestion/config.py` | Shared config: 39 columns, 24-month window, dataset/table names |
| `ingestion/download_bts.py` | Download monthly BTS zip files with retry; skips months already downloaded |
| `ingestion/load_to_bigquery.py` | Read 39 columns, cast types, load into `raw.flights` (one partition per month, overwrite on reload) |
| `ingestion/load_lookups.py` | Load lookup tables `raw.l_unique_carriers`, `raw.l_airport_id` |
| `ingestion/reconcile.py` | Compare row counts per month: source files vs BigQuery |

Run from the repo root (inside `.venv`):

```bash
python -m ingestion.download_bts
python -m ingestion.load_to_bigquery
python -m ingestion.load_lookups
python -m ingestion.reconcile
```

**Result:** `raw.flights` holds 14,082,099 rows (Oct 2024 – Sep 2026); reconciliation 24/24 months matched.

**Design notes**
- **ELT:** Python only selects columns, casts types and adds `YearMonth`; all cleaning is left to dbt.
- **Idempotent:** downloads write to `.part` then rename; loads use `WRITE_TRUNCATE` on the `YearMonth` partition, so re-running any month never duplicates rows.
- **Partitioning:** integer-range on `YearMonth` instead of `FlightDate`, because the BigQuery sandbox expires date partitions older than 60 days.
- **Auth:** service account key is read from `GOOGLE_APPLICATION_CREDENTIALS` and is never committed.

