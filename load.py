import pandas as pd
import sqlite3
import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DB_NAME = "users.db"

def load_users():
    try:
        logging.info("Starting data load into SQLite")

        # Read validated data
        df = pd.read_csv("users_validated.csv")

        # Connect to SQLite
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Create table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT,
                city TEXT,
                zipcode TEXT,
                company TEXT
            )
        """)

        # Insert data
        for _, row in df.iterrows():
            cursor.execute("""
                INSERT OR IGNORE INTO users
                (user_id, name, email, city, zipcode, company)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                int(row["user_id"]),
                row["name"],
                row["email"],
                row["city"],
                row["zipcode"],
                row["company"]
            ))

        conn.commit()
        conn.close()

        logging.info(f"Inserted {len(df)} records into SQLite")
        print("✅ Data loaded into users.db successfully")

    except Exception as e:
        logging.error(f"Data load failed: {e}")
        print("❌ Data load failed")


if __name__ == "__main__":
    load_users()
