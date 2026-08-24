import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

raw = {}
for t in tickers:
    d = yf.download(t, start="2000-01-01", end="2026-08-24", auto_adjust=False)
    if isinstance(d.columns, pd.MultiIndex):
        d.columns = d.columns.get_level_values(0)
    raw[t] = d['Adj Close']
df = pd.DataFrame(raw).dropna()


colors = {'KO': '#c8102e', 'SPY': '#1f4e79', 'XLP': '#2e7d32'}
windows = [("2000-01-03", "Indexed to 100 at 2000"),
           ("2013-01-02", "Indexed to 100 at 2013")]

fig, axes = plt.subplots(1, 2, figsize=(15, 6))

for ax, (start, title) in zip(axes, windows):
    sub = df.loc[start:]
    norm = sub / sub.iloc[0] * 100
    for t in tickers:
        final = norm[t].iloc[-1] / 100 - 1
        ax.plot(norm.index, norm[t], color=colors[t],
                linewidth=1, label=f"{t}  {final:+.0%}")
    ax.set_yscale('log')
    ax.set_title(title)
    ax.legend(loc='upper left')
    ax.grid(alpha=0.3)
    


plt.tight_layout()
plt.savefig("ko_period_sensitivity.png", dpi=150)
plt.show()