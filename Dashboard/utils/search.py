"""
Medicine Search Engine for HRS Dashboard.
Supports case-insensitive, prefix, partial, alias, and generic name matching.
"""
import pandas as pd
from typing import List


# Common medicine aliases (brand → generic mapping for fuzzy matching)
ALIAS_MAP = {
    "advil": "Ibuprofen",
    "motrin": "Ibuprofen",
    "brufen": "Ibuprofen",
    "tylenol": "Paracetamol",
    "calpol": "Paracetamol",
    "panadol": "Paracetamol",
    "dolo": "Paracetamol",
    "amoxil": "Amoxicillin",
    "zithromax": "Azithromycin",
    "azithral": "Azithromycin",
    "glucophage": "Metformin",
    "glycomet": "Metformin",
    "lipitor": "Atorvastatin",
    "prilosec": "Omeprazole",
    "omez": "Omeprazole",
    "zyrtec": "Zyrtec",
    "cetzine": "Cetirizine",
    "cozaar": "Losartan",
    "ventolin": "Salbutamol",
    "asthalin": "Salbutamol",
    "decadron": "Dexamethasone",
    "lopressor": "Metoprolol",
    "betaloc": "Metoprolol",
    "cipro": "Ciprofloxacin",
    "ciplox": "Ciprofloxacin",
    "plavix": "Clopidogrel",
    "lantus": "Insulin Glargine",
    "norvasc": "Amlodipine",
    "protonix": "Pantoprazole",
    "pantocid": "Pantoprazole",
    "zofran": "Ondansetron",
    "lasix": "Furosemide",
    "ultram": "Tramadol",
    "imbruvica": "Ibrutinib",
    "ibrance": "Ibrance",
    "gleevec": "Imatinib",
    "coumadin": "Warfarin",
    "synthroid": "Levothyroxine",
    "eltroxin": "Levothyroxine",
    "thyronorm": "Levothyroxine",
}


def search_medicines(query: str, medicines_df: pd.DataFrame) -> pd.DataFrame:
    """
    Searches the medicines DataFrame with multi-strategy matching.

    Matching strategies (applied in order, results merged):
      1. Prefix match on medicine name
      2. Partial/substring match on medicine name
      3. Alias match (brand name → generic medicine name)
      4. Generic name match
      5. Brand list substring match

    All matching is case-insensitive.
    """
    if not query or not query.strip():
        return medicines_df

    q = query.strip().lower()
    results = set()

    # Special handling for "generic" keyword to return all generic formulations
    if q == "generic":
        gen_mask = medicines_df['generic_name'].notna() & (medicines_df['generic_name'].str.strip() != "")
        results.update(medicines_df[gen_mask].index.tolist())

    # 1. Prefix match on name
    prefix_mask = medicines_df['name'].str.lower().str.startswith(q)
    results.update(medicines_df[prefix_mask].index.tolist())

    # 2. Partial / substring match on name
    partial_mask = medicines_df['name'].str.lower().str.contains(q, na=False)
    results.update(medicines_df[partial_mask].index.tolist())

    # 3. Alias match
    alias_target = ALIAS_MAP.get(q)
    if alias_target:
        alias_mask = medicines_df['name'].str.lower() == alias_target.lower()
        results.update(medicines_df[alias_mask].index.tolist())

    # Also check partial alias keys
    for alias_key, alias_val in ALIAS_MAP.items():
        if alias_key.startswith(q):
            alias_mask = medicines_df['name'].str.lower() == alias_val.lower()
            results.update(medicines_df[alias_mask].index.tolist())

    # 4. Generic name match
    generic_mask = medicines_df['generic_name'].str.lower().str.contains(q, na=False)
    results.update(medicines_df[generic_mask].index.tolist())

    # 5. Brand list substring match
    brand_mask = medicines_df['brands'].str.lower().str.contains(q, na=False)
    results.update(medicines_df[brand_mask].index.tolist())

    if results:
        matched_df = medicines_df.loc[sorted(results)].copy()
        # Sort: prefix matches first, then alphabetical
        matched_df['_prefix'] = matched_df['name'].str.lower().str.startswith(q)
        matched_df = matched_df.sort_values(by=['_prefix', 'name'], ascending=[False, True])
        matched_df = matched_df.drop(columns=['_prefix'])
        return matched_df

    return pd.DataFrame(columns=medicines_df.columns)
