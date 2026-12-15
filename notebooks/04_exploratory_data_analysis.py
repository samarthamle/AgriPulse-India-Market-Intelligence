# ==========================================
# AGRIPULSE INDIA
# EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned dataset
file_path = Path("data/processed/agmarknet_cleaned.csv")
df = pd.read_csv(file_path)

# Create output folder
output_folder = Path("reports/eda")
output_folder.mkdir(parents=True, exist_ok=True)

print("========== DATASET OVERVIEW ==========")

print("Total Records:", len(df))
print("Total Commodities:", df["commodity"].nunique())
print("Total States:", df["state"].nunique())
print("Total Districts:", df["district"].nunique())
print("Total Markets:", df["market"].nunique())

# ------------------------------------------
# 1. TOP 10 COMMODITIES
# ------------------------------------------

commodity_counts = (
    df["commodity"]
    .value_counts()
    .head(10)
)

print("\n========== TOP 10 COMMODITIES ==========")
print(commodity_counts)

plt.figure(figsize=(10, 6))
commodity_counts.sort_values().plot(kind="barh")

plt.title("Top 10 Commodities by Market Records")
plt.xlabel("Number of Records")
plt.ylabel("Commodity")
plt.tight_layout()

plt.savefig(output_folder / "top_10_commodities.png")
plt.close()

# ------------------------------------------
# 2. STATE-WISE MARKET COVERAGE
# ------------------------------------------

state_counts = (
    df["state"]
    .value_counts()
    .head(10)
)

print("\n========== TOP 10 STATES ==========")
print(state_counts)

plt.figure(figsize=(10, 6))
state_counts.sort_values().plot(kind="barh")

plt.title("Top 10 States by Market Records")
plt.xlabel("Number of Records")
plt.ylabel("State")
plt.tight_layout()

plt.savefig(output_folder / "state_wise_market_coverage.png")
plt.close()

# ------------------------------------------
# 3. COMMODITY PRICE ANALYSIS
# ------------------------------------------

commodity_prices = (
    df.groupby("commodity")
    .agg(
        record_count=("modal_price", "count"),
        average_modal_price=("modal_price", "mean"),
        minimum_price=("min_price", "min"),
        maximum_price=("max_price", "max")
    )
    .sort_values("record_count", ascending=False)
)

print("\n========== COMMODITY PRICE ANALYSIS ==========")
print(commodity_prices.head(10))

commodity_prices.to_csv(
    output_folder / "commodity_price_summary.csv"
)

# ------------------------------------------
# 4. TOMATO PRICE DISTRIBUTION
# ------------------------------------------

tomato_data = df[
    df["commodity"].str.lower() == "tomato"
]

if not tomato_data.empty:

    print("\n========== TOMATO PRICE SUMMARY ==========")
    print(tomato_data["modal_price"].describe())

    plt.figure(figsize=(10, 6))
    plt.hist(tomato_data["modal_price"], bins=20)

    plt.title("Tomato Modal Price Distribution Across Markets")
    plt.xlabel("Modal Price")
    plt.ylabel("Number of Records")
    plt.tight_layout()

    plt.savefig(output_folder / "tomato_price_distribution.png")
    plt.close()

# ------------------------------------------
# 5. FINAL SUMMARY
# ------------------------------------------

print("\n========== EDA COMPLETED ==========")
print("Charts and summary saved in:", output_folder)