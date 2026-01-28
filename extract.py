import requests
import pandas as pd
import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_URL = "https://jsonplaceholder.typicode.com/users"


def extract_users():
    try:
        logging.info("Starting data extraction from API")

        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()  # API error check

        users = response.json()

        # Convert JSON to DataFrame
        df = pd.DataFrame(users)

        # Save raw data
        df.to_csv("users_raw.csv", index=False)

        logging.info(f"Successfully extracted {len(df)} records")
        print("✅ users_raw.csv created successfully")

    except requests.exceptions.RequestException as e:
        logging.error(f"API request failed: {e}")
        print("❌ API request failed")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print("❌ Unexpected error occurred")


if __name__ == "__main__":
    extract_users()
