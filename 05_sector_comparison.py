import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

tickers = ["KO", "SPY", "XLP"]
raw = {}
for t in tickers:
    d = yf.download(t, start="2000-01-01", end="2026-08-24", auto_adjust=False)
    if isinstance(d.columns, pd.MultiIndex):
        d.columns = d.columns.get_level_values(0)
    raw[t] = d['Adj Close']

df = pd.DataFrame(raw).dropna()
norm = df / df.iloc[0] * 100
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 9), sharex=True,
                               gridspec_kw={'height_ratios': [2, 1]})

colors = {'KO': '#c8102e', 'SPY': '#1f4e79', 'XLP': '#2e7d32'}
for t in tickers:
    ax1.plot(norm.index, norm[t], color=colors[t], linewidth=1, label=t)
ax1.set_yscale('log')
ax1.set_title("KO vs SPY vs XLP, Total Return, Indexed to 100 at 2000")
ax1.legend()
ax1.grid(alpha=0.3)

ax2.plot(norm.index, norm['KO'] / norm['XLP'], color='#333333',
         linewidth=1, label='KO / XLP')
ax2.plot(norm.index, norm['XLP'] / norm['SPY'], color='#8e24aa',
         linewidth=1, label='XLP / SPY')
ax2.axhline(1.0, color='red', linestyle='--', linewidth=0.8)
ax2.set_title("Relative Strength: KO vs sector, and sector vs market")
ax2.legend()
ax2.grid(alpha=0.3)
for ax in (ax1, ax2):
    ax.axvline(pd.Timestamp("2013-01-01"), color='gray',
               linestyle=':', linewidth=1)
ax1.annotate("2013", xy=(pd.Timestamp("2013-01-01"), ax1.get_ylim()[1]),
             xytext=(5, -15), textcoords='offset points',
             fontsize=9, color='gray')

plt.tight_layout()
plt.savefig("ko_xlp_spy.png", dpi=150)
plt.show()
for ax in (ax1, ax2):
    ax.axvline(pd.Timestamp("2013-01-01"), color='gray',
               linestyle=':', linewidth=1)


print(f"Start date: {df.index[0].date()}\n")
for t in tickers:
    print(f"{t} total return: {norm[t].iloc[-1] / 100 - 1:.1%}")
print(f"\nKO / XLP  final ratio: {(norm['KO'] / norm['XLP']).iloc[-1]:.3f}")
print(f"XLP / SPY final ratio: {(norm['XLP'] / norm['SPY']).iloc[-1]:.3f}")

sub = norm.loc["2013-01-01":]
sub = sub / sub.iloc[0] * 100
print("\n--- 2013 to present only ---")
for t in tickers:
    print(f"{t}: {sub[t].iloc[-1] / 100 - 1:.1%}")