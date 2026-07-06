"""
Database initialization script for HRS Dashboard.
Creates the SQLite schema and loads sample data from CSV files.
"""
import sqlite3
import csv
import os

DB_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_DIR, "medicines.db")
SAMPLE_DIR = os.path.join(os.path.dirname(DB_DIR), "sample_data")

SCHEMA = """
CREATE TABLE IF NOT EXISTS medicines (
    medicine_id             INTEGER PRIMARY KEY,
    name                    TEXT NOT NULL,
    generic_name            TEXT,
    category                TEXT,
    medicine_type           TEXT,
    prescription_required   TEXT,
    brands                  TEXT,
    common_uses             TEXT,
    contraindications       TEXT,
    current_stock           INTEGER DEFAULT 0,
    threshold               INTEGER DEFAULT 0,
    upper_bound             INTEGER DEFAULT 0,
    daily_consumption       REAL DEFAULT 0,
    storage_location        TEXT,
    earliest_expiry         TEXT,
    latest_expiry           TEXT,
    demand_stability        TEXT,
    seasonal_exposure       TEXT,
    inventory_criticality   TEXT,
    substitutes_available   TEXT,
    primary_clinical_areas  TEXT
);

CREATE TABLE IF NOT EXISTS inventory_history (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    date            TEXT NOT NULL,
    medicine_id     INTEGER NOT NULL,
    medicine_name   TEXT,
    stock_level     INTEGER,
    consumption     INTEGER,
    restock         INTEGER DEFAULT 0,
    stock_change    INTEGER,
    inventory_health INTEGER,
    FOREIGN KEY (medicine_id) REFERENCES medicines(medicine_id)
);

CREATE INDEX IF NOT EXISTS idx_inv_med_id ON inventory_history(medicine_id);
CREATE INDEX IF NOT EXISTS idx_inv_date ON inventory_history(date);
CREATE INDEX IF NOT EXISTS idx_med_name ON medicines(name);
"""


def init_database() -> None:
    """Creates the database, schema, and loads sample data with robust exception handling."""
    try:
        # Avoid removing DB if it exists in a volume to preserve data, but for init script
        # if the goal is to reset, we'll keep the remove if you want. Wait, the prompt says:
        # "without requiring manual setup... persist SQLite database through mounted volumes"
        # If it removes DB every time, persistence is useless! So we shouldn't remove DB if it exists with data.
        if not os.path.exists(DB_PATH):
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            # Create tables
            cursor.executescript(SCHEMA)

            # Load medicines
            medicines_csv = os.path.join(SAMPLE_DIR, "medicines.csv")
            if os.path.exists(medicines_csv):
                with open(medicines_csv, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        cursor.execute("""
                            INSERT INTO medicines (
                                medicine_id, name, generic_name, category, medicine_type,
                                prescription_required, brands, common_uses, contraindications,
                                current_stock, threshold, upper_bound, daily_consumption,
                                storage_location, earliest_expiry, latest_expiry,
                                demand_stability, seasonal_exposure, inventory_criticality,
                                substitutes_available, primary_clinical_areas
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """, (
                            int(row['medicine_id']), row['name'], row['generic_name'],
                            row['category'], row['medicine_type'], row['prescription_required'],
                            row['brands'], row['common_uses'], row['contraindications'],
                            int(row['current_stock']), int(row['threshold']), int(row['upper_bound']),
                            float(row['daily_consumption']), row['storage_location'],
                            row['earliest_expiry'], row['latest_expiry'],
                            row['demand_stability'], row['seasonal_exposure'], row['inventory_criticality'],
                            row['substitutes_available'], row['primary_clinical_areas']
                        ))
                print(f"Loaded {cursor.execute('SELECT COUNT(*) FROM medicines').fetchone()[0]} medicines.")

            # Load inventory history
            history_csv = os.path.join(SAMPLE_DIR, "inventory_history.csv")
            if os.path.exists(history_csv):
                with open(history_csv, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    batch = []
                    for row in reader:
                        batch.append((
                            row['date'], int(row['medicine_id']), row['medicine_name'],
                            int(row['stock_level']), int(row['consumption']),
                            int(row['restock']), int(row['stock_change']),
                            int(row['inventory_health'])
                        ))
                    cursor.executemany("""
                        INSERT INTO inventory_history (
                            date, medicine_id, medicine_name, stock_level,
                            consumption, restock, stock_change, inventory_health
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, batch)
                print(f"Loaded {cursor.execute('SELECT COUNT(*) FROM inventory_history').fetchone()[0]} history records.")

            conn.commit()
            conn.close()
            print(f"Database initialized at {DB_PATH}")
        else:
            print(f"Database already exists at {DB_PATH}. Skipping initialization to preserve data.")
    except sqlite3.Error as e:
        print(f"SQLite Error during database initialization: {e}")
    except Exception as e:
        print(f"Unexpected error during database initialization: {e}")


if __name__ == "__main__":
    init_database()
