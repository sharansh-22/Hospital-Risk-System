# HRS Phase 1 - Validation Report: Data Quality Audit

This report documents the results of the data quality audit and validation gate executed on the raw hospital admissions dataset.

---

## 1. Quality Gate Architecture

The data pipeline incorporates a two-tier validation process defined in `Data/metadata/schema.yaml`:
1. **Schema Check**: Validates columns, required fields, and basic datatypes (e.g. date formatting).
2. **Range & Logical Constraint Check**: Asserts numeric bounds (e.g., $0 \le \text{age} \le 120$) and chronological order (e.g., $\text{admission\_date} \le \text{discharge\_date}$).

---

## 2. Ingestion Validation Results

A sample validation run was executed on `Data/raw/admissions_raw.csv` (containing 3,551 records) and `Data/processed/daily_disease_counts.parquet`:

### 2.1 Raw Admissions Audit
* **Schema Validation**: **FAIL**
  * **Issue**: The pipeline detected 68 records where the critical field `diagnosis_name` was null/empty.
  * **Severity**: Low. Handled gracefully by the data standardizer.
* **Range Validation**: **PASS**
  * Age fields were verified to be within $[0, 120]$.
  * Admission dates were confirmed to precede discharge dates in all populated fields.

### 2.2 Processed Time Series Audit
* **Schema Validation**: **PASS**
  * Standardized names mapped cleanly to vocabulary terms (Influenza, Pneumonia, COVID-19, Asthma, Cardiovascular, Gastroenteritis, Bronchitis).
  * Missing diagnosis names were resolved to "Unknown".
* **Range Validation**: **PASS**
  * Date sequences were regularized without gaps.
  * Daily admission counts were verified to be non-negative integers ($\ge 0$).

---

## 3. Data Cleansing & Imputation Strategy

To resolve raw anomalies, the following production-grade cleaning steps were applied in `Data/cleaning/cleaning_pipelines.py`:
* **Missing Age**: Imputed using the median age of the dataset ($45$ years).
* **Missing Diagnosis Names**: Substituted with the label `"Unknown"`.
* **Casing & Spacing**: Trimmed white spaces and converted inconsistent terms to canonical categories via standard regular expressions (defined in `Data/cleaning/standardizer.py`).
* **Aggregation**: Aligned records into regular daily and weekly grids, filling days with no admissions as $0$ counts.

---

## 4. Certification
The processed dataset `daily_disease_counts.parquet` is certified as **clean, standardized, and validated** for statistical modeling and exploratory analysis.
