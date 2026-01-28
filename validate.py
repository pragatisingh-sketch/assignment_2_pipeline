import pandas as pd
import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def validate_users():
    try:
        logging.info("Starting data validation")

        df = pd.read_csv("users_transformed.csv")

        valid_rows = []
        seen_user_ids = set()

        rejected_count = 0

        for _, row in df.iterrows():
            user_id = row["user_id"]
            email = str(row["email"])
            city = str(row["city"])
            zipcode = str(row["zipcode"])

            # Rule 1: Duplicate user_id
            if user_id in seen_user_ids:
                rejected_count += 1
                continue

            # Rule 2: Email must contain '@'
            if "@" not in email:
                rejected_count += 1
                continue

            # Rule 3: City should not be null or empty
            if city.strip() == "" or city.lower() == "nan":
                rejected_count += 1
                continue

            # Rule 4: Zipcode length >= 5
            if len(zipcode) < 5:
                rejected_count += 1
                continue

            seen_user_ids.add(user_id)
            valid_rows.append(row)

        validated_df = pd.DataFrame(valid_rows)

        validated_df.to_csv("users_validated.csv", index=False)

        logging.info(
            f"Validation completed. Valid records: {len(validated_df)}, Rejected records: {rejected_count}"
        )

        print("✅ users_validated.csv created")
        print(f"Valid records: {len(validated_df)}")
        print(f"Rejected records: {rejected_count}")

    except Exception as e:
        logging.error(f"Validation failed: {e}")
        print("❌ Validation failed")


if __name__ == "__main__":
    validate_users()
