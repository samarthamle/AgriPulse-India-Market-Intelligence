
# ==========================================
# AGRIPULSE INDIA
# REAL DATASET INSPECTION
# ==========================================

import pandas as pd
from pathlib import Path

# Dataset path
file_path = Path("data/raw/agmarknet_mandi_prices.csv")

# Load dataset
df = pd.read_csv(file_path)

# 1. Dataset overview
print("\n========== DATASET OVERVIEW ==========")

print("Dataset Shape:", df.shape)

# 2. First five records
print("\n========== FIRST 5 RECORDS ==========")

print(df.head())

# 3. Column information
print("\n========== COLUMN INFORMATION ==========")

print(df.info())

# 4. Missing values
print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

# 5. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")

print(df.duplicated().sum())

# 6. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")

print(df.describe(include="all"))

# 7. Dataset columns
print("\n========== COLUMN NAMES ==========")

print(df.columns.tolist())

print("\nAGriPulse: Dataset Inspection Completed!")
