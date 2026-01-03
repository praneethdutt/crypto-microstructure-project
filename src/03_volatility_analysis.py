import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
FILE_PATH = os.path.join(DATA_DIR, "btc_returns_volatility.csv")

df = pd.read_csv(FILE_PATH)
df['timestamp'] = pd.to_datetime(df['timestamp'])

# drop NA rows from rolling vol
df = df.dropna(subset=['log_return'])

# ========== VOLATILITY CLUSTERING ANALYSIS ==========

# absolute returns are a proxy for volatility
df['abs_return'] = df['log_return'].abs()

# lagged absolute return
df['abs_return_lag1'] = df['abs_return'].shift(1)

# correlation — key indicator of clustering
vol_cluster_corr = df[['abs_return', 'abs_return_lag1']].corr().iloc[0,1]

print(f"\nVolatility clustering correlation (abs returns vs 1-lag): {vol_cluster_corr:.4f}")

# ========== VOLUME VS VOLATILITY ==========

df['volume_shifted'] = df['volume'].shift(1)

volume_vol_corr = df[['volume_shifted', 'abs_return']].corr().iloc[0,1]

print(f"Correlation between volume and next-period volatility: {volume_vol_corr:.4f}")

# ========== SAVE SUMMARY ==========

summary_path = os.path.join(DATA_DIR, "microstructure_summary.txt")

with open(summary_path, "w") as f:
    f.write("Crypto Microstructure Summary\n")
    f.write("---------------------------------\n")
    f.write(f"Volatility clustering correlation: {vol_cluster_corr:.4f}\n")
    f.write(f"Volume -> next period volatility correlation: {volume_vol_corr:.4f}\n")

print(f"\nSummary written to: {summary_path}")
