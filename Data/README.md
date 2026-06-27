# Data Module

This directory governs all data ingestion, preprocessing, normalization, and quality validation tasks.

## Directory Layout
* `raw/`: Place immutable raw source files here (e.g. SQL dumps, CSVs).
* `processed/`: Output directory for cleaned and validated time series datasets.
* `cleaning/`: Pipeline modules for standardizing disease definitions and handling missing records.
* `validation/`: Statistical/logical checks ensuring records meet datatype, range, and format constraints.
* `metadata/`: Contains metadata declarations including schema schemas and data dictionaries.

## Run Pipelines
To execute the cleaning pipeline and run validation gates:
```bash
conda run -n HRS python cleaning/cleaning_pipelines.py
```
