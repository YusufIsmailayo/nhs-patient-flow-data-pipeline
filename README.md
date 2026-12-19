# NHS Outpatient Attendances Pipeline — 113 Million Attendances

A Bronze → Silver → Gold medallion pipeline over NHS England's outpatient
attendance statistics for 2024/25. It turns the published "All Attendances"
table into clean, reusable outputs: **113.2 million attendances** in England,
broken down by **88 specialties** and **24 age bands**.

---

## Correction (19 December 2026)

An earlier version of this README, and the Medium article below, said the
pipeline covered **226 million** attendances. That was wrong: it counted every
attendance twice.

The source sheet has a "Total Activity" row that already adds up every
specialty, and the Gold scripts summed it together with the specialty rows.
The correct total for 2024/25 is **113,225,153**. The age-band output had the
same problem and an extra one (it also summed the all-ages column), so it was
four times too high. The earlier README's "152 NHS Trusts" figure is also
removed: this table is national, by specialty, and has no trust breakdown.

The Gold scripts now drop the total row and check that the specialty rows,
and the age bands, add up to the published total. A run stops with an error
if they don't.

---

## The Problem

NHS England publishes outpatient activity as formatted Excel tables, with
header rows, totals and footnotes mixed in with the data. This pipeline loads
the table once, cleans and types it in Silver, and builds Gold outputs that
answer specific questions, checked against the published total.

---

## Key Findings

| Metric | Value |
|--------|-------|
| Total attendances, England, 2024/25 | 113,225,153 |
| Specialties | 88 (plus "Not Known") |
| Largest by volume | Allied Health Professional (13.6m, 12.0%), then Ophthalmology (9.7m, 8.6%) |
| Specialties making up half of all attendances | 8 |
| Age bands | 24 (plus "unknown") |

---

## Medium Article

Published in **Towards Artificial Intelligence**. Its headline figure of 226 million is wrong; see the correction above.

👉 [I Processed 226 Million NHS Patient Records — Here's What I Found](https://medium.com/towards-artificial-intelligence/i-processed-226-million-nhs-patient-records-heres-what-i-found-c35455d3c5f1)

---

## Structure

```
data/raw/       : original source files (not committed)
data/bronze/    : ingested raw file copies
data/silver/    : cleaned, typed, conformed parquet table
data/gold/      : analytics-ready output tables
src/pipelines/  : pipeline scripts
notebooks/      : exploration and checks
docs/           : architecture, data dictionary, design decisions
```

## Quickstart

1. Download `outpatients_all_attendances_2024_25.xlsx` from NHS England's Hospital Outpatient Activity 2024-25 publication into `data/raw/`
2. Run each pipeline layer in order:

```bash
python src/pipelines/run_bronze.py
python src/pipelines/run_silver_rtt_provider.py
python src/pipelines/run_gold_attendances_by_specialty.py
python src/pipelines/run_gold_attendances_by_age_band.py
python src/pipelines/run_gold_specialty_share.py
```

## Principles

- Raw data is never modified
- Every output is reproducible
- Each layer has clear rules and responsibilities
- Silver is built once and reused by all Gold outputs

---

For detailed design decisions, see [docs/architecture.md](docs/architecture.md).
For column definitions, see [docs/data_dictionary.md](docs/data_dictionary.md).

---

## Related Work

- **Project 2:** [NHS RTT Incomplete Pathways Pipeline](https://github.com/YusufIsmailayo/nhs-rtt-incomplete-pathways-pipeline)
- **Published in Towards Artificial Intelligence:** [The NHS Postcode Lottery Is Real — I Built a Pipeline to Measure It](https://medium.com/towards-artificial-intelligence/the-nhs-postcode-lottery-is-real-i-built-a-pipeline-to-measure-it-04b343f7953e)

---

*Built by [Yusuf Ismail](https://github.com/YusufIsmailayo) — Data Engineer focused on NHS pipelines and public sector analytics.*
