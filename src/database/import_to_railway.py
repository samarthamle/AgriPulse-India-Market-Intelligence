
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Find project root and load .env
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# Read Railway credentials
required_vars = [
    "RAILWAY_DB_HOST",
    "RAILWAY_DB_PORT",
    "RAILWAY_DB_USER",
    "RAILWAY_DB_PASSWORD",
    "RAILWAY_DB_NAME"
]

missing = [var for var in required_vars if not os.getenv(var)]

if missing:
    raise ValueError(f"Missing environment variables: {missing}")

# Connect to Railway MySQL
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("RAILWAY_DB_USER"),
    password=os.getenv("RAILWAY_DB_PASSWORD"),
    host=os.getenv("RAILWAY_DB_HOST"),
    port=int(os.getenv("RAILWAY_DB_PORT")),
    database=os.getenv("RAILWAY_DB_NAME")
)

engine = create_engine(connection_url)

try:
    # Check existing records to prevent accidental duplicates
    with engine.connect() as connection:
        existing_count = connection.execute(
            text("SELECT COUNT(*) FROM agmarknet_prices")
        ).scalar()

    if existing_count > 0:
        raise RuntimeError(
            f"Railway table already contains {existing_count} records. "
            "Migration stopped to prevent duplicates."
        )

    # Read cleaned CSV
    csv_path = PROJECT_ROOT / "data" / "processed" / "agmarknet_cleaned.csv"
    df = pd.read_csv(csv_path)

    # Convert arrival date
    df["arrival_date"] = pd.to_datetime(
        df["arrival_date"]
    ).dt.date

    print(f"Records ready for upload: {len(df)}")
    print("Uploading data to Railway...")

    # Upload in batches
    df.to_sql(
        name="agmarknet_prices",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    # Verify upload
    with engine.connect() as connection:
        final_count = connection.execute(
            text("SELECT COUNT(*) FROM agmarknet_prices")
        ).scalar()

    print("\nMigration completed!")
    print(f"Records uploaded: {len(df)}")
    print(f"Total Railway records: {final_count}")

finally:
    engine.dispose()
