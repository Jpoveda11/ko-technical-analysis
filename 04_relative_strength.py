import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

ko = yf.download("KO", start="2000-01-01", end="2026-08-24", auto_adjust=False)
spy = yf.download("SPY", start="2000-01-01", end="2026-08-24", auto_adjust=False)

for df in (ko, spy):
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

df = pd.DataFrame({
    'KO': ko['Adj Close'],
    'SPY': spy['Adj Close']
}).dropna()

norm = df / df.iloc[0] * 100
norm['Ratio'] = norm['KO'] / norm['SPY']
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 9), sharex=True,
                               gridspec_kw={'height_ratios': [2, 1]})

ax1.plot(norm.index, norm['KO'], color='#c8102e', linewidth=1, label='KO')
ax1.plot(norm.index, norm['SPY'], color='#1f4e79', linewidth=1, label='SPY')
ax1.set_yscale('log')
ax1.set_title("KO vs SPY, Total Return, Indexed to 100 at 2000-01-03")
ax1.legend()
ax1.grid(alpha=0.3)

ax2.plot(norm.index, norm['Ratio'], color='#333333', linewidth=1)
ax2.axhline(1.0, color='red', linestyle='--', linewidth=0.8)
ax2.set_title("KO / SPY Relative Strength (above 1.0 = KO outperforming since 2000)")
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("ko_vs_spy.png", dpi=150)
plt.show()

print(f"KO total return:  {norm['KO'].iloc[-1] / 100 - 1:.1%}")
print(f"SPY total return: {norm['SPY'].iloc[-1] / 100 - 1:.1%}")
print(f"Final ratio:      {norm['Ratio'].iloc[-1]:.3f}")