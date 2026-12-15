# ==========================================
# AGRIPULSE INDIA
# STEPCORRELATION ANALYSIS
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned data
df = pd.read_csv("data/processed/agmarknet_cleaned.csv")

output_folder = Path("reports/statistics")
output_folder.mkdir(parents=True, exist_ok=True)

price_columns = [
    "min_price",
    "max_price",
    "modal_price"
]

# ------------------------------------------
# 1. PEARSON CORRELATION
# ------------------------------------------

pearson_corr = df[price_columns].corr(
    method="pearson"
)

print("\n========== PEARSON CORRELATION ==========")
print(pearson_corr.round(4))

# ------------------------------------------
# 2. SPEARMAN CORRELATION
# ------------------------------------------

spearman_corr = df[price_columns].corr(
    method="spearman"
)

print("\n========== SPEARMAN CORRELATION ==========")
print(spearman_corr.round(4))

# ------------------------------------------
# 3. CORRELATION HEATMAP
# ------------------------------------------

plt.figure(figsize=(8, 6))

plt.imshow(
    pearson_corr,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(price_columns)),
    price_columns,
    rotation=30
)

plt.yticks(
    range(len(price_columns)),
    price_columns
)

for i in range(len(price_columns)):
    for j in range(len(price_columns)):
        plt.text(
            j,
            i,
            f"{pearson_corr.iloc[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.title("Agricultural Price Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    output_folder / "price_correlation_heatmap.png"
)

plt.close()

# ------------------------------------------
# 4. SAVE CORRELATION RESULTS
# ------------------------------------------

pearson_corr.to_csv(
    output_folder / "pearson_correlation.csv"
)

spearman_corr.to_csv(
    output_folder / "spearman_correlation.csv"
)

print("\nCorrelation analysis completed!")
print("Results saved in:", output_folder)