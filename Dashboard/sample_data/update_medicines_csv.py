import pandas as pd
import os

csv_path = "Dashboard/sample_data/medicines.csv"
df = pd.read_csv(csv_path)

# Dictionary mapping medicine category/name to clinical areas and characteristics
# derived from the research layer's statistical classifications
metadata = {
    "Ibuprofen": {
        "upper_bound": 6000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "General Medicine; Pain Management; Rheumatology"
    },
    "Paracetamol": {
        "upper_bound": 10000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "General Medicine; Pediatrics; Emergency Care"
    },
    "Amoxicillin": {
        "upper_bound": 5000, "demand_stability": "Moderate", "seasonal_exposure": "Moderate",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Infectious Diseases; General Medicine; Otorhinolaryngology"
    },
    "Azithromycin": {
        "upper_bound": 3000, "demand_stability": "Moderate", "seasonal_exposure": "High",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Infectious Diseases; Respiratory Illnesses; Pulmonology"
    },
    "Metformin": {
        "upper_bound": 8000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Endocrinology; General Medicine"
    },
    "Atorvastatin": {
        "upper_bound": 7000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Cardiology; Internal Medicine"
    },
    "Omeprazole": {
        "upper_bound": 5000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "Gastroenterology; General Medicine"
    },
    "Cetirizine": {
        "upper_bound": 9000, "demand_stability": "Moderate", "seasonal_exposure": "High",
        "inventory_criticality": "Low", "substitutes_available": "Yes",
        "primary_clinical_areas": "Allergy & Immunology; General Medicine"
    },
    "Losartan": {
        "upper_bound": 4000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Cardiology; Nephrology"
    },
    "Salbutamol": {
        "upper_bound": 2500, "demand_stability": "Moderate", "seasonal_exposure": "High",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Respiratory Illnesses; Pulmonology; Emergency Care"
    },
    "Dexamethasone": {
        "upper_bound": 2000, "demand_stability": "Moderate", "seasonal_exposure": "Moderate",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Immunology; Emergency Care; Endocrinology"
    },
    "Metoprolol": {
        "upper_bound": 4500, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Cardiology"
    },
    "Ciprofloxacin": {
        "upper_bound": 3000, "demand_stability": "Moderate", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Infectious Diseases; Urology; General Medicine"
    },
    "Clopidogrel": {
        "upper_bound": 3500, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Cardiology; Chronic Care"
    },
    "Insulin Glargine": {
        "upper_bound": 1000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "Critical", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Endocrinology; Diabetes Care"
    },
    "Amlodipine": {
        "upper_bound": 6000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Cardiology"
    },
    "Pantoprazole": {
        "upper_bound": 7500, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "Gastroenterology; General Medicine"
    },
    "Ondansetron": {
        "upper_bound": 4000, "demand_stability": "Moderate", "seasonal_exposure": "Moderate",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "Oncology Care; Gastroenterology; Emergency Care"
    },
    "Furosemide": {
        "upper_bound": 5000, "demand_stability": "Moderate", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Cardiology; Nephrology; Emergency Care"
    },
    "Tramadol": {
        "upper_bound": 1500, "demand_stability": "Moderate", "seasonal_exposure": "Low",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "Pain Management; Surgery Care; Orthopedics"
    },
    "Ibrutinib": {
        "upper_bound": 150, "demand_stability": "Low", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "No",
        "primary_clinical_areas": "Oncology Care; Hematology"
    },
    "Ibrance": {
        "upper_bound": 100, "demand_stability": "Low", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "No",
        "primary_clinical_areas": "Oncology Care; Breast Care"
    },
    "Imatinib": {
        "upper_bound": 200, "demand_stability": "Low", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "No",
        "primary_clinical_areas": "Oncology Care; Hematology"
    },
    "Warfarin": {
        "upper_bound": 2000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Cardiology; Hematology"
    },
    "Levothyroxine": {
        "upper_bound": 8000, "demand_stability": "High", "seasonal_exposure": "Low",
        "inventory_criticality": "High", "substitutes_available": "Yes",
        "primary_clinical_areas": "Chronic Care; Endocrinology"
    }
}

# Apply columns
upper_bounds = []
demand_stabilities = []
seasonal_exposures = []
inventory_criticalities = []
substitutes_availables = []
primary_clinical_areas = []

for idx, row in df.iterrows():
    name = row["name"]
    meta = metadata.get(name, {
        "upper_bound": int(row["threshold"] * 3), "demand_stability": "Moderate", "seasonal_exposure": "Low",
        "inventory_criticality": "Medium", "substitutes_available": "Yes",
        "primary_clinical_areas": "General Medicine"
    })
    upper_bounds.append(meta["upper_bound"])
    demand_stabilities.append(meta["demand_stability"])
    seasonal_exposures.append(meta["seasonal_exposure"])
    inventory_criticalities.append(meta["inventory_criticality"])
    substitutes_availables.append(meta["substitutes_available"])
    primary_clinical_areas.append(meta["primary_clinical_areas"])

df["upper_bound"] = upper_bounds
df["demand_stability"] = demand_stabilities
df["seasonal_exposure"] = seasonal_exposures
df["inventory_criticality"] = inventory_criticalities
df["substitutes_available"] = substitutes_availables
df["primary_clinical_areas"] = primary_clinical_areas

df.to_csv(csv_path, index=False)
print("Updated medicines.csv with new columns.")
