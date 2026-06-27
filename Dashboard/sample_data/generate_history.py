"""
Generate realistic 90-day inventory history for all 25 medicines.
Includes seasonal patterns, weekend dips, restocking spikes, and noise.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

medicines = {
    1:  {"name": "Ibuprofen",         "base_stock": 2500, "daily_avg": 65,  "volatility": 12},
    2:  {"name": "Paracetamol",       "base_stock": 4500, "daily_avg": 120, "volatility": 25},
    3:  {"name": "Amoxicillin",       "base_stock": 800,  "daily_avg": 55,  "volatility": 15},
    4:  {"name": "Azithromycin",      "base_stock": 500,  "daily_avg": 30,  "volatility": 8},
    5:  {"name": "Metformin",         "base_stock": 3000, "daily_avg": 85,  "volatility": 18},
    6:  {"name": "Atorvastatin",      "base_stock": 200,  "daily_avg": 70,  "volatility": 14},
    7:  {"name": "Omeprazole",        "base_stock": 2000, "daily_avg": 50,  "volatility": 10},
    8:  {"name": "Cetirizine",        "base_stock": 100,  "daily_avg": 45,  "volatility": 20},
    9:  {"name": "Losartan",          "base_stock": 500,  "daily_avg": 40,  "volatility": 8},
    10: {"name": "Salbutamol",        "base_stock": 900,  "daily_avg": 25,  "volatility": 10},
    11: {"name": "Dexamethasone",     "base_stock": 250,  "daily_avg": 15,  "volatility": 6},
    12: {"name": "Metoprolol",        "base_stock": 1800, "daily_avg": 42,  "volatility": 9},
    13: {"name": "Ciprofloxacin",     "base_stock": 150,  "daily_avg": 28,  "volatility": 7},
    14: {"name": "Clopidogrel",       "base_stock": 1300, "daily_avg": 35,  "volatility": 8},
    15: {"name": "Insulin Glargine",  "base_stock": 200,  "daily_avg": 12,  "volatility": 4},
    16: {"name": "Amlodipine",        "base_stock": 800,  "daily_avg": 55,  "volatility": 11},
    17: {"name": "Pantoprazole",      "base_stock": 3000, "daily_avg": 68,  "volatility": 14},
    18: {"name": "Ondansetron",       "base_stock": 700,  "daily_avg": 38,  "volatility": 9},
    19: {"name": "Furosemide",        "base_stock": 2000, "daily_avg": 48,  "volatility": 12},
    20: {"name": "Tramadol",          "base_stock": 300,  "daily_avg": 10,  "volatility": 3},
    21: {"name": "Ibrutinib",         "base_stock": 20,   "daily_avg": 2,   "volatility": 1},
    22: {"name": "Ibrance",           "base_stock": 15,   "daily_avg": 1,   "volatility": 1},
    23: {"name": "Imatinib",          "base_stock": 60,   "daily_avg": 2,   "volatility": 1},
    24: {"name": "Warfarin",          "base_stock": 350,  "daily_avg": 18,  "volatility": 5},
    25: {"name": "Levothyroxine",     "base_stock": 3000, "daily_avg": 75,  "volatility": 16},
}

start_date = datetime(2025, 3, 26)
days = 90
records = []

for med_id, info in medicines.items():
    stock = info["base_stock"]
    for day in range(days):
        date = start_date + timedelta(days=day)
        weekday = date.weekday()

        # Weekend consumption dip
        weekend_factor = 0.6 if weekday >= 5 else 1.0

        # Seasonal boost for certain categories in winter months
        month = date.month
        seasonal_factor = 1.0
        if info["name"] in ["Salbutamol", "Dexamethasone"] and month in [12, 1, 2]:
            seasonal_factor = 1.4

        # Daily consumption with noise
        consumption = max(0, int(
            info["daily_avg"] * weekend_factor * seasonal_factor
            + np.random.normal(0, info["volatility"])
        ))

        # Restocking event ~every 14 days
        restock = 0
        if day > 0 and day % 14 == 0:
            restock = int(info["daily_avg"] * np.random.uniform(10, 16))

        stock = stock - consumption + restock
        stock = max(0, stock)

        # Calculate health snapshot
        threshold = {
            1: 500, 2: 800, 3: 600, 4: 400, 5: 700, 6: 500, 7: 450, 8: 600,
            9: 400, 10: 300, 11: 200, 12: 400, 13: 350, 14: 350, 15: 150,
            16: 500, 17: 550, 18: 400, 19: 450, 20: 200, 21: 20, 22: 15,
            23: 25, 24: 250, 25: 600
        }[med_id]

        if threshold > 0:
            ratio = stock / threshold
            health = min(100, max(0, int(ratio * 50)))  # 50% at threshold
        else:
            health = 100

        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "medicine_id": med_id,
            "medicine_name": info["name"],
            "stock_level": stock,
            "consumption": consumption,
            "restock": restock,
            "stock_change": restock - consumption,
            "inventory_health": health
        })

df = pd.DataFrame(records)
output_path = os.path.join(os.path.dirname(__file__), "inventory_history.csv")
df.to_csv(output_path, index=False)
print(f"Generated {len(df)} inventory history records for {len(medicines)} medicines across {days} days.")
