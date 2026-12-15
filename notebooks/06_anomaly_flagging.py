import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/agmarknet_cleaned.csv")

print("Original Records:", len(df))

# 1. Flag low minimum prices
df["low_min_price_flag"] = df["min_price"] < 100

# 2. Flag low modal prices
df["low_modal_price_flag"] = df["modal_price"] < 100

# 3. Flag unusually wide price ranges
df["price_spread"] = df["max_price"] - df["min_price"]

df["wide_price_range_flag"] = (
    df["price_spread"] > df["modal_price"]
)

# 4. Combine anomaly flags
df["anomaly_flag"] = (
    df["low_min_price_flag"] |
    df["low_modal_price_flag"] |
    df["wide_price_range_flag"]
)

# 5. Display results
print("\n========== ANOMALY FLAG SUMMARY ==========")

print("Low Minimum Price:", df["low_min_price_flag"].sum())
print("Low Modal Price:", df["low_modal_price_flag"].sum())
print("Wide Price Range:", df["wide_price_range_flag"].sum())
print("Total Flagged Records:", df["anomaly_flag"].sum())

# 6. Save flagged dataset
output_file = Path(
    "data/processed/agmarknet_anomaly_flagged.csv"
)

df.to_csv(output_file, index=False)

# 7. Save only flagged records for review
flagged_records = df[df["anomaly_flag"]]

flagged_records.to_csv(
    "reports/eda/anomaly_review_records.csv",
    index=False
)

print("\nFinal Records:", len(df))
print("Flagged Records:", len(flagged_records))
print("Saved:", output_file)

print("\nAnomaly Flagging Completed!")