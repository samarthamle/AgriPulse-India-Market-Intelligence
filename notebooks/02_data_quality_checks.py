
# ==========================================
# AGRIPULSE INDIA
# DATA QUALITY ASSESSMENT
# ==========================================

import pandas as pd
from pathlib import Path

# Load dataset
file_path = Path("data/raw/agmarknet_mandi_prices.csv")
df = pd.read_csv(file_path)

print("\n========== 1. DATE VALIDATION ==========")

df["Arrival_Date"] = pd.to_datetime(
    df["Arrival_Date"],
    errors="coerce",
    dayfirst=True
)

print("Invalid Dates:", df["Arrival_Date"].isna().sum())
print("Earliest Date:", df["Arrival_Date"].min())
print("Latest Date:", df["Arrival_Date"].max())

print("\n========== 2. PRICE VALIDATION ==========")

min_col = "Min_x0020_Price"
max_col = "Max_x0020_Price"
modal_col = "Modal_x0020_Price"

# Check negative or zero prices
print("Zero/Negative Minimum Prices:",
      (df[min_col] <= 0).sum())

print("Zero/Negative Maximum Prices:",
      (df[max_col] <= 0).sum())

print("Zero/Negative Modal Prices:",
      (df[modal_col] <= 0).sum())

# Check logical price relationships
invalid_price_range = (
    (df[min_col] > df[max_col]) |
    (df[modal_col] < df[min_col]) |
    (df[modal_col] > df[max_col])
)

print("Invalid Price Relationships:",
      invalid_price_range.sum())

print("\n========== 3. UNIQUE VALUE ANALYSIS ==========")

for column in ["State", "Commodity", "Variety", "Grade"]:

    print(f"\nUnique {column}:",
          df[column].nunique())

    print(df[column].value_counts().head(10))

print("\n========== 4. EXTREME PRICE RECORDS ==========")

print(
    df.nlargest(10, modal_col)[
        ["State", "District", "Market",
         "Commodity", "Arrival_Date", modal_col]
    ]
)

print("\n========== 5. DATA QUALITY SUMMARY ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nAgriPulse Data Quality Assessment Completed!")
