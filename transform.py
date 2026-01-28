import pandas as pd
import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def transform_users():
    try:
        logging.info("Starting data transformation")

        # Read raw data
        df = pd.read_csv("users_raw.csv")

        # Flatten nested columns
        df["city"] = df["address"].apply(lambda x: eval(x).get("city"))
        df["zipcode"] = df["address"].apply(lambda x: eval(x).get("zipcode"))
        df["company"] = df["company"].apply(lambda x: eval(x).get("name"))

        # Select required columns
        clean_df = df[[
            "id",
            "name",
            "email",
            "city",
            "zipcode",
            "company"
        ]]

        # Rename columns
        clean_df.columns = [
            "user_id",
            "name",
            "email",
            "city",
            "zipcode",
            "company"
        ]

        # Save transformed data
        clean_df.to_csv("users_transformed.csv", index=False)

        logging.info("Data transformation completed successfully")
        print("✅ users_transformed.csv created")

    except Exception as e:
        logging.error(f"Transformation failed: {e}")
        print("❌ Transformation failed")


if __name__ == "__main__":
    transform_users()
