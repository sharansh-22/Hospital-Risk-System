"""
Analytics utility functions for the HRS Dashboard.
Provides aggregate computations for the Analytics page.
"""
import pandas as pd
import json
import os
from Dashboard.utils.db import query_df, get_all_medicines
from Dashboard.utils.health_score import compute_health_score


def get_top_consumed(n: int = 10) -> pd.DataFrame:
    """Returns the top N medicines by total consumption over the tracked period."""
    return query_df("""
        SELECT medicine_name, SUM(consumption) as total_consumption,
               ROUND(AVG(consumption), 1) as avg_daily_consumption
        FROM inventory_history
        GROUP BY medicine_id
        ORDER BY total_consumption DESC
        LIMIT ?
    """, (n,))


def get_most_stable(n: int = 10) -> pd.DataFrame:
    """Returns medicines with the lowest coefficient of variation in stock levels."""
    df = query_df("""
        SELECT medicine_name, medicine_id,
               AVG(stock_level) as avg_stock,
               ROUND(
                   CASE WHEN AVG(stock_level) > 0
                        THEN (1.0 * SQRT(SUM((stock_level - (SELECT AVG(stock_level) FROM inventory_history ih2
                                               WHERE ih2.medicine_id = inventory_history.medicine_id)) *
                                              (stock_level - (SELECT AVG(stock_level) FROM inventory_history ih2
                                               WHERE ih2.medicine_id = inventory_history.medicine_id))) / COUNT(*))
                             ) / AVG(stock_level) * 100
                        ELSE 999
                   END, 2) as cv_percent
        FROM inventory_history
        GROUP BY medicine_id
        ORDER BY cv_percent ASC
        LIMIT ?
    """, (n,))
    return df


def get_most_volatile(n: int = 10) -> pd.DataFrame:
    """Returns medicines with the highest day-to-day stock change variance."""
    df = query_df("""
        SELECT medicine_name, medicine_id,
               ROUND(AVG(ABS(stock_change)), 1) as avg_abs_change,
               MAX(ABS(stock_change)) as max_abs_change
        FROM inventory_history
        GROUP BY medicine_id
        ORDER BY avg_abs_change DESC
        LIMIT ?
    """, (n,))
    return df


def get_low_inventory_medicines() -> pd.DataFrame:
    """Returns medicines whose latest stock is at or below threshold."""
    medicines = get_all_medicines()
    low = medicines[medicines['current_stock'] <= medicines['threshold']].copy()
    low['deficit'] = low['threshold'] - low['current_stock']
    return low.sort_values(by='deficit', ascending=False)


def get_expiring_soon(days: int = 180) -> pd.DataFrame:
    """Returns medicines with earliest expiry within N days from today."""
    medicines = get_all_medicines()
    medicines['earliest_expiry'] = pd.to_datetime(medicines['earliest_expiry'])
    cutoff = pd.Timestamp.now() + pd.Timedelta(days=days)
    expiring = medicines[medicines['earliest_expiry'] <= cutoff].copy()
    expiring['days_until_expiry'] = (expiring['earliest_expiry'] - pd.Timestamp.now()).dt.days
    return expiring.sort_values(by='days_until_expiry', ascending=True)


def get_health_distribution() -> pd.DataFrame:
    """Returns a binned distribution of inventory health scores."""
    medicines = get_all_medicines()
    scores = []
    for _, row in medicines.iterrows():
        score = compute_health_score(
            int(row['current_stock']),
            int(row['threshold']),
            float(row['daily_consumption'])
        )
        scores.append({"name": row['name'], "health_score": score})
    df = pd.DataFrame(scores)
    return df


def get_research_outputs() -> dict:
    """
    Loads pre-computed research layer outputs.
    Does NOT rerun any analytical pipelines.
    """
    base = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                        "Disease_Trend_Analysis", "outputs")

    result = {"metrics": None, "partitions": None}

    metrics_path = os.path.join(base, "metrics_summary.csv")
    if os.path.exists(metrics_path):
        result["metrics"] = pd.read_csv(metrics_path)

    partitions_path = os.path.join(base, "partitions", "predictability_groups.json")
    if os.path.exists(partitions_path):
        with open(partitions_path, 'r') as f:
            result["partitions"] = json.load(f)

    return result
