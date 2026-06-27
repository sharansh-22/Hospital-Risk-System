# Data Dictionary

This document details the schema definitions for the datasets used in the Hospital Risk System (HRS) Phase 1 research.

## 1. Raw Admissions Table (`Data/raw/`)

This table represents individual patient admission records.

| Column | Data Type | Description | Constraints / Validation |
| :--- | :--- | :--- | :--- |
| `admission_id` | String | Unique identifier for the admission event. | Primary Key. Cannot be null. |
| `patient_id` | String | Unique identifier for the patient. | Cannot be null. |
| `admission_date` | Date / DateTime | The date the patient was admitted. | Cannot be null. Format: YYYY-MM-DD. |
| `discharge_date` | Date / DateTime | The date the patient was discharged. | Can be null if patient is still admitted. Must be $\ge$ `admission_date`. |
| `diagnosis_code` | String | ICD-10 or clinical classification code. | Standardized code structure. |
| `diagnosis_name` | String | Descriptive name of the primary diagnosis. | Normalization maps synonyms to canonical form. |
| `age` | Integer | Patient age in years at the time of admission. | Range: [0, 120]. |

## 2. Processed Time Series Table (`Data/processed/`)

This table represents daily aggregated admission counts by disease.

| Column | Data Type | Description | Constraints / Validation |
| :--- | :--- | :--- | :--- |
| `date` | Date | The aggregation date. | Cannot be null. Format: YYYY-MM-DD. |
| `disease` | String | Canonical disease name. | Matches standardized vocabulary. |
| `admission_count` | Integer | Total number of patients admitted with this primary diagnosis on this date. | $\ge 0$. |
