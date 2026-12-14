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

## Early findings (September 2026, 1 month sample)
- On-time rate: 77.1% of completed flights; cancellation rate: 0.85%.
- Late-arriving aircraft is the largest delay cause (40.9% of delay minutes), ahead of carrier (29.6%) and NAS (24.6%).
- On-time rate drops through the day, from 92.3% (early morning) to 65.5% (19:00–19:59), consistent with delay propagation.

Details: [docs/week1_exploration.md](docs/week1_exploration.md)



