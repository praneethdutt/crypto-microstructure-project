import os
import ccxt
import pandas as pd

print("Connecting to Binance...")

exchange = ccxt.binance()

symbol = 'BTC/USDT'
timeframe = '1m'
limit = 1000

data = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

df = pd.DataFrame(data, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')

# ---------- FIX STARTS HERE ----------

# get absolute path of THIS script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# go one level up to project root
PROJECT_ROOT = os.path.join(BASE_DIR, "..")

# point to the data folder
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

# create folder if missing
os.makedirs(DATA_DIR, exist_ok=True)

# final file path
FILE_PATH = os.path.join(DATA_DIR, "btcusdt_1m.csv")

df.to_csv(FILE_PATH, index=False)

print(f"Data saved successfully to: {FILE_PATH}")
# ---------- FIX ENDS HERE ----------
