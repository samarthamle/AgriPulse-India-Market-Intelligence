# ==========================================
# AGRIPULSE INDIA
# STATISTICAL ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/agmarknet_cleaned.csv")

output_folder = Path("reports/statistics")
output_folder.mkdir(parents=True, exist_ok=True)

print("========== DESCRIPTIVE STATISTICS ==========")

print(df["modal_price"].describe())

# ------------------------------------------
# 1. COMMODITY-WISE STATISTICS
# ------------------------------------------

commodity_stats = (
    df.groupby("commodity")
    .agg(
        record_count=("modal_price", "count"),
        average_price=("modal_price", "mean"),
        median_price=("modal_price", "median"),
        std_price=("modal_price", "std"),
        minimum_price=("modal_price", "min"),
        maximum_price=("modal_price", "max")
    )
)

# Calculate coefficient of variation
commodity_stats["cv_percentage"] = (
    commodity_stats["std_price"] /
    commodity_stats["average_price"]
) * 100

# Focus on commodities with at least 10 records
commodity_stats = commodity_stats[
    commodity_stats["record_count"] >= 10
]

commodity_stats = commodity_stats.sort_values(
    "average_price",
    ascending=False
)

print("\n========== TOP 10 COMMODITIES BY AVERAGE PRICE ==========")

print(commodity_stats.head(10).round(2))

# ------------------------------------------
# 2. HIGHEST PRICE VARIABILITY
# ------------------------------------------

print("\n========== TOP 10 COMMODITIES BY PRICE VARIABILITY ==========")

print(
    commodity_stats.sort_values(
        "cv_percentage",
        ascending=False
    ).head(10).round(2)
)

# ------------------------------------------
# 3. STATE-WISE STATISTICS
# ------------------------------------------

state_stats = (
    df.groupby("state")
    .agg(
        record_count=("modal_price", "count"),
        average_modal_price=("modal_price", "mean"),
        median_modal_price=("modal_price", "median"),
        market_count=("market", "nunique")
    )
    .sort_values(
        "average_modal_price",
        ascending=False
    )
)

print("\n========== TOP 10 STATES BY AVERAGE MODAL PRICE ==========")

print(state_stats.head(10).round(2))

# ------------------------------------------
# 4. SAVE RESULTS
# ------------------------------------------

commodity_stats.to_csv(
    output_folder / "commodity_statistical_summary.csv"
)

state_stats.to_csv(
    output_folder / "state_statistical_summary.csv"
)

print("\n========== STATISTICAL ANALYSIS COMPLETED ==========")

print("Commodity statistics saved.")
print("State statistics saved.")
print("Output folder:", output_folder)