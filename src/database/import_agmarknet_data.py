import pandas as pd
from mysql_connection import engine

# Load cleaned dataset
file_path = "data/processed/agmarknet_cleaned.csv"

df = pd.read_csv(file_path)

# Convert arrival_date to date format
df["arrival_date"] = pd.to_datetime(
    df["arrival_date"]
).dt.date

# Import data into MySQL
print("Starting data import...")

df.to_sql(
    name="agmarknet_prices",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=1000,
    method="multi"
)

print("Data imported successfully!")
print("Total records imported:", len(df))