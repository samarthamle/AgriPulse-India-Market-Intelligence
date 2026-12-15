# ==========================================
# AGRIPULSE INDIA
# DATA CLEANING
# ==========================================

import pandas as pd
from pathlib import Path

# File paths
raw_file = Path("data/raw/agmarknet_mandi_prices.csv")
output_file = Path("data/processed/agmarknet_cleaned.csv")

# Load original dataset
df = pd.read_csv(raw_file)

print("Original Dataset Shape:", df.shape)

# 1. Clean column names
df.columns = (
    df.columns
    .str.replace("_x0020_", "_", regex=False)
    .str.strip()
    .str.lower()
)

# 2. Clean text columns
text_columns = [
    "state",
    "district",
    "market",
    "commodity",
    "variety",
    "grade"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# 3. Convert date column
df["arrival_date"] = pd.to_datetime(
    df["arrival_date"],
    errors="coerce",
    dayfirst=True
)

# 4. Convert price columns to numeric
price_columns = [
    "min_price",
    "max_price",
    "modal_price"
]

for column in price_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# 5. Remove exact duplicate records
df = df.drop_duplicates()

# 6. Remove records with invalid essential fields
required_columns = [
    "state",
    "district",
    "market",
    "commodity",
    "arrival_date",
    "min_price",
    "max_price",
    "modal_price"
]

df = df.dropna(subset=required_columns)

# 7. Validate price relationships
df = df[
    (df["min_price"] > 0) &
    (df["max_price"] > 0) &
    (df["modal_price"] > 0) &
    (df["min_price"] <= df["max_price"]) &
    (df["modal_price"] >= df["min_price"]) &
    (df["modal_price"] <= df["max_price"])
]

# 8. Save cleaned dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

# 9. Final report
print("\n========== CLEANING SUMMARY ==========")

print("Cleaned Dataset Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nCleaned Columns:")
print(df.columns.tolist())

print("\nSaved File:", output_file)

print("\nAgriPulse Data Cleaning Completed!")