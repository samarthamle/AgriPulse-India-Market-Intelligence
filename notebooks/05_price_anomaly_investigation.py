import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/agmarknet_cleaned.csv")

print("========== LOW PRICE INVESTIGATION ==========")

# 1. Records with minimum price below 100
low_min_prices = df[df["min_price"] < 100]

print("\nRecords with Minimum Price Below 100:")
print("Total:", len(low_min_prices))

print(
    low_min_prices[
        ["state", "district", "market", "commodity",
         "min_price", "max_price", "modal_price"]
    ].head(20).to_string(index=False)
)

# 2. Records with modal price below 100
low_modal_prices = df[df["modal_price"] < 100]

print("\nRecords with Modal Price Below 100:")
print("Total:", len(low_modal_prices))

print(
    low_modal_prices[
        ["state", "district", "market", "commodity",
         "min_price", "max_price", "modal_price"]
    ].head(20).to_string(index=False)
)

# 3. Commodity-wise suspicious price count
print("\n========== COMMODITY-WISE LOW PRICE COUNT ==========")

print(
    low_min_prices.groupby("commodity")
    .size()
    .sort_values(ascending=False)
    .head(15)
)

# 4. Save suspicious records for review
output_folder = Path("reports/eda")
output_folder.mkdir(parents=True, exist_ok=True)

low_min_prices.to_csv(
    output_folder / "low_minimum_price_records.csv",
    index=False
)

low_modal_prices.to_csv(
    output_folder / "low_modal_price_records.csv",
    index=False
)

print("\nInvestigation files saved in:", output_folder)