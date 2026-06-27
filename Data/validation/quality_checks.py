import os
import yaml
import pandas as pd
import numpy as np
from typing import Dict, Any, Tuple

def load_schema(schema_path: str = "Data/metadata/schema.yaml") -> Dict[str, Any]:
    """Loads the schema definition file."""
    if not os.path.exists(schema_path):
        # Fallback path if run from subfolder
        schema_path = os.path.join(os.path.dirname(__file__), "../metadata/schema.yaml")
    
    with open(schema_path, 'r') as f:
        return yaml.safe_load(f)

def validate_schema(df: pd.DataFrame, schema_key: str) -> Tuple[bool, list]:
    """
    Checks if a DataFrame matches the expected columns, data types, and nullability
    prescribed in the schema.yaml.
    """
    schema = load_schema()
    if schema_key not in schema:
        raise ValueError(f"Schema key '{schema_key}' not defined in schema.yaml")
        
    config = schema[schema_key]["columns"]
    errors = []
    
    # 1. Column presence check
    for col, settings in config.items():
        if settings.get("required", False) and col not in df.columns:
            errors.append(f"Missing required column: {col}")
            continue
            
        if col not in df.columns:
            continue
            
        # 2. Nullability check
        if not settings.get("nullable", True):
            null_count = df[col].isna().sum()
            if null_count > 0:
                errors.append(f"Column '{col}' has {null_count} null value(s) but is non-nullable.")
                
        # 3. Type check (simplified for pandas types)
        expected_type = settings.get("type")
        if expected_type == "datetime":
            if not pd.api.types.is_datetime64_any_dtype(df[col]):
                errors.append(f"Column '{col}' is expected to be datetime, but got {df[col].dtype}.")
        elif expected_type == "integer":
            # Allow float if nullable, but it must be integer-convertible
            non_nulls = df[col].dropna()
            if not (pd.api.types.is_integer_dtype(df[col]) or np.all(non_nulls == non_nulls.astype(int))):
                errors.append(f"Column '{col}' is expected to be integer, but got {df[col].dtype}.")
        elif expected_type == "string":
            if not pd.api.types.is_object_dtype(df[col]) and not pd.api.types.is_string_dtype(df[col]):
                errors.append(f"Column '{col}' is expected to be string/object, but got {df[col].dtype}.")
                
    return len(errors) == 0, errors

def validate_ranges(df: pd.DataFrame, schema_key: str) -> Tuple[bool, list]:
    """
    Validates that numeric variables and date logical conditions fall within
    physically/logically valid boundaries.
    """
    schema = load_schema()
    if schema_key not in schema:
        raise ValueError(f"Schema key '{schema_key}' not defined in schema.yaml")
        
    config = schema[schema_key]["columns"]
    errors = []
    
    for col, settings in config.items():
        if col not in df.columns:
            continue
            
        # Min/max boundary checks
        min_val = settings.get("min_value")
        max_val = settings.get("max_value")
        
        if min_val is not None:
            violation_count = (df[col] < min_val).sum()
            if violation_count > 0:
                errors.append(f"Column '{col}' has {violation_count} value(s) below min threshold {min_val}.")
                
        if max_val is not None:
            violation_count = (df[col] > max_val).sum()
            if violation_count > 0:
                errors.append(f"Column '{col}' has {violation_count} value(s) above max threshold {max_val}.")
                
    # Logic checks across columns
    if schema_key == "raw_admissions":
        # admission_date <= discharge_date
        if 'admission_date' in df.columns and 'discharge_date' in df.columns:
            valid_dates = df.dropna(subset=['admission_date', 'discharge_date'])
            date_violations = (valid_dates['admission_date'] > valid_dates['discharge_date']).sum()
            if date_violations > 0:
                errors.append(f"Found {date_violations} records where admission_date is after discharge_date.")
                
    return len(errors) == 0, errors


if __name__ == "__main__":
    import sys
    raw_path = "Data/raw/admissions_raw.csv"
    processed_path = "Data/processed/daily_disease_counts.parquet"
    
    print("Running Quality Checks...")
    
    # Validate raw data if exists
    if os.path.exists(raw_path):
        df_raw = pd.read_csv(raw_path)
        # Temp convert for type checking validation
        df_raw['admission_date'] = pd.to_datetime(df_raw['admission_date'], errors='coerce')
        df_raw['discharge_date'] = pd.to_datetime(df_raw['discharge_date'], errors='coerce')
        
        ok_schema, errs_schema = validate_schema(df_raw, "raw_admissions")
        ok_range, errs_range = validate_ranges(df_raw, "raw_admissions")
        
        print(f"Raw Admissions Schema Check: {'PASS' if ok_schema else 'FAIL'}")
        for err in errs_schema:
            print(f"  - {err}")
        print(f"Raw Admissions Range Check: {'PASS' if ok_range else 'FAIL'}")
        for err in errs_range:
            print(f"  - {err}")
            
    # Validate processed data if exists
    if os.path.exists(processed_path):
        df_proc = pd.read_parquet(processed_path)
        # Convert date to datetime if not already
        df_proc['date'] = pd.to_datetime(df_proc['date'], errors='coerce')
        
        ok_schema, errs_schema = validate_schema(df_proc, "processed_time_series")
        ok_range, errs_range = validate_ranges(df_proc, "processed_time_series")
        
        print(f"Processed Time Series Schema Check: {'PASS' if ok_schema else 'FAIL'}")
        for err in errs_schema:
            print(f"  - {err}")
        print(f"Processed Time Series Range Check: {'PASS' if ok_range else 'FAIL'}")
        for err in errs_range:
            print(f"  - {err}")
            
    print("Validation checks complete.")
