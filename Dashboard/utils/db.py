"""
Database connection utility for the HRS Dashboard.
Provides a cached connection factory and common query helpers.
"""
import sqlite3
import os
import pandas as pd

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "database", "medicines.db")


def get_connection():
    """Returns a new SQLite connection with row factory enabled."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def query_df(sql: str, params: tuple = ()) -> pd.DataFrame:
    """Executes a SQL query and returns result as a pandas DataFrame."""
    conn = get_connection()
    df = pd.read_sql_query(sql, conn, params=params)
    conn.close()
    return df


def query_one(sql: str, params: tuple = ()):
    """Executes a SQL query and returns a single row as a dict."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(sql, params)
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None


def get_all_medicines() -> pd.DataFrame:
    """Returns all medicines with their current inventory state."""
    return query_df("SELECT * FROM medicines ORDER BY name ASC")


def get_medicine_by_id(medicine_id: int) -> dict:
    """Returns a single medicine record by ID."""
    return query_one("SELECT * FROM medicines WHERE medicine_id = ?", (medicine_id,))


def get_inventory_history(medicine_id: int) -> pd.DataFrame:
    """Returns the full inventory history for a given medicine."""
    return query_df(
        "SELECT * FROM inventory_history WHERE medicine_id = ? ORDER BY date ASC",
        (medicine_id,)
    )


def get_latest_inventory_snapshot() -> pd.DataFrame:
    """Returns the most recent inventory record for each medicine."""
    return query_df("""
        SELECT ih.*
        FROM inventory_history ih
        INNER JOIN (
            SELECT medicine_id, MAX(date) as max_date
            FROM inventory_history
            GROUP BY medicine_id
        ) latest ON ih.medicine_id = latest.medicine_id AND ih.date = latest.max_date
        ORDER BY ih.medicine_name ASC
    """)
