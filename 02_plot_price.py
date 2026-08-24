import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter


data = pd.read_csv("ko_raw.csv", header=[0, 1], index_col=0, parse_dates=True)
data.columns = data.columns.get_level_values(0)
fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(data.index, data['Close'], linewidth=1, color='#c8102e')
ax.set_title("Coca-Cola (KO) Daily Close, Split-Adjusted, 2000-2026")
ax.set_ylabel("Price (USD)")
ax.grid(alpha=0.3)
ax.set_yscale('log')
ax.yaxis.set_major_formatter(ScalarFormatter())
ax.set_yticks([20, 30, 40, 50, 60, 70, 80, 90, 100])
plt.tight_layout()
plt.savefig("ko_price.png", dpi=150)
plt.show()