import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

data = pd.read_csv("ko_raw.csv", header=[0, 1], index_col=0, parse_dates=True)
data.columns = data.columns.get_level_values(0)
data['SMA50'] = data['Close'].rolling(window=50).mean()
fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(data.index, data['Close'], linewidth=1, color='#c8102e', label='Close')
ax.plot(data.index, data['SMA50'], linewidth=1.2, color='#1f4e79', label='50-day SMA')
ax.set_yscale('log')
ax.yaxis.set_major_formatter(ScalarFormatter())
ax.set_yticks([20, 30, 40, 50, 60, 70, 80, 90, 100])
ax.set_title("Coca-Cola (KO) Close and 50-Day Simple Moving Average, 2000-2026")
ax.set_ylabel("Price (USD)")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("ko_sma50.png", dpi=150)
plt.show()

above = data['Close'] > data['SMA50']
crossings = above.ne(above.shift()) & data['SMA50'].notna()

for label, start, end in [("2004-2007", "2004-01-01", "2007-12-31"),
                          ("2012-2015", "2012-01-01", "2015-12-31")]:
    n = crossings.loc[start:end].sum()
    print(f"{label}: {n} crossings")