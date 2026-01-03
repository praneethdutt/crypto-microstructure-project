import os
import pandas as pd
import numpy as np

# ---------- load data ----------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
FILE_PATH = os.path.join(DATA_DIR, "btcusdt_1m.csv")

df = pd.read_csv(FILE_PATH)

df['timestamp'] = pd.to_datetime(df['timestamp'])

df = df.sort_values('timestamp')

# ---------- compute returns ----------

df['return'] = df['close'].pct_change()

# log returns (used in quant research)
df['log_return'] = np.log(df['close'] / df['close'].shift(1))

# ---------- rolling volatility (1hr & 4hr) ----------

# 60 minutes = 60 candles
df['vol_60m'] = df['log_return'].rolling(60).std() * np.sqrt(60)

# 240 minutes = 4 hours
df['vol_240m'] = df['log_return'].rolling(240).std() * np.sqrt(240)

print(df[['timestamp','close','log_return','vol_60m','vol_240m']].tail())

# ---------- save output ----------

OUTPUT_PATH = os.path.join(DATA_DIR, "btc_returns_volatility.csv")
df.to_csv(OUTPUT_PATH, index=False)

print(f"\nSaved enriched dataset to: {OUTPUT_PATH}")
