import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
FILE_PATH = os.path.join(DATA_DIR, "btc_returns_volatility.csv")

df = pd.read_csv(FILE_PATH)
df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('timestamp')

# create charts output folder
CHART_DIR = os.path.join(DATA_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# ================= VOLATILITY OVER TIME =================

plt.figure(figsize=(12,6))
plt.plot(df['timestamp'], df['vol_60m'], label='60-min Volatility')
plt.title("BTC — Rolling 60-Min Volatility")
plt.xlabel("Time")
plt.ylabel("Volatility")
plt.legend()
plt.tight_layout()

vol_chart = os.path.join(CHART_DIR, "volatility_60m.png")
plt.savefig(vol_chart)
plt.close()

print(f"Saved: {vol_chart}")

# ================= VOLUME VS VOLATILITY =================

df['abs_return'] = df['log_return'].abs()

plt.figure(figsize=(8,6))
plt.scatter(df['volume'], df['abs_return'], alpha=0.3)
plt.title("BTC — Volume vs Absolute Return (Volatility Proxy)")
plt.xlabel("Volume")
plt.ylabel("Absolute Log-Return")
plt.tight_layout()

vol_vol_chart = os.path.join(CHART_DIR, "volume_vs_volatility.png")
plt.savefig(vol_vol_chart)
plt.close()

print(f"Saved: {vol_vol_chart}")

# ================= INTRADAY PATTERNS =================

df['hour'] = df['timestamp'].dt.hour

hourly = df.groupby('hour').agg({
    'abs_return':'mean',
    'volume':'mean'
}).reset_index()

plt.figure(figsize=(10,6))
plt.plot(hourly['hour'], hourly['abs_return'])
plt.title("BTC — Average Volatility by Hour of Day")
plt.xlabel("Hour (UTC)")
plt.ylabel("Average Absolute Return")
plt.xticks(range(0,24))
plt.tight_layout()

intraday_vol_chart = os.path.join(CHART_DIR, "intraday_volatility.png")
plt.savefig(intraday_vol_chart)
plt.close()

print(f"Saved: {intraday_vol_chart}")

plt.figure(figsize=(10,6))
plt.plot(hourly['hour'], hourly['volume'])
plt.title("BTC — Average Volume by Hour of Day")
plt.xlabel("Hour (UTC)")
plt.ylabel("Average Volume")
plt.xticks(range(0,24))
plt.tight_layout()

intraday_vol_chart = os.path.join(CHART_DIR, "intraday_volume.png")
plt.savefig(intraday_vol_chart)
plt.close()

print(f"Saved: {intraday_vol_chart}")

print("\nAll charts generated successfully 🎯")
