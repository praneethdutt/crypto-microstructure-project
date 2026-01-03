import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
FILE_PATH = os.path.join(DATA_DIR, "btc_returns_volatility.csv")

df = pd.read_csv(FILE_PATH)
df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('timestamp')

# ======= BUILD A SIMPLE ORDER-FLOW STYLE SIGNAL =======

# price change * volume = rough proxy for buying vs selling pressure
df['price_change'] = df['close'].diff()
df['signed_volume'] = df['price_change'].apply(np.sign) * df['volume']

# rolling order flow imbalance signal
df['ofi_signal'] = df['signed_volume'].rolling(10).mean()   # 10-minute pressure

# ======= FUTURE RETURNS TO TEST PREDICTABILITY =======

df['future_return'] = df['log_return'].shift(-5)   # next 5-minute return

# drop missing rows
df = df.dropna(subset=['ofi_signal','future_return'])

# correlation test
corr = df[['ofi_signal','future_return']].corr().iloc[0,1]

print(f"\nCorrelation between OFI signal and future returns: {corr:.4f}")

# ======= SIMPLE LONG/SHORT STRATEGY TEST =======

df['signal'] = np.where(df['ofi_signal'] > 0, 1, -1)

df['strategy_return'] = df['signal'] * df['future_return']

cum_ret = df['strategy_return'].cumsum()
total_return = cum_ret.iloc[-1]
sharpe = df['strategy_return'].mean() / df['strategy_return'].std() * np.sqrt(252*24*60)  # minute data annualization

print(f"\nTotal Strategy Return (log terms): {total_return:.4f}")
print(f"Sharpe Ratio Estimate: {sharpe:.2f}")

# ======= SAVE RESULTS =======

results_path = os.path.join(DATA_DIR, "ofi_results_summary.txt")
with open(results_path, "w") as f:
    f.write("Order Flow Signal Research\n")
    f.write("---------------------------\n")
    f.write(f"OFI vs future returns correlation: {corr:.4f}\n")
    f.write(f"Total log return: {total_return:.4f}\n")
    f.write(f"Sharpe Estimate: {sharpe:.2f}\n")
