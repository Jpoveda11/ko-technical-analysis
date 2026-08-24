# ko-technical-analysis
Measurement choices and performance attribution: a case study on Coca-Cola, 2000-2026
# Measurement Choices and Performance Attribution: Coca-Cola, 2000–2026

A case study in how measurement decisions — benchmark selection, start date, and price series adjustment — change the conclusions drawn about a security's performance. Coca-Cola (KO) is the subject; the methodology is the point.

The headline result: KO's price chart shows a strong, sustained uptrend since 2011. KO also underperformed the S&P 500 by 162 percentage points over the full period. Both statements are true, and the first one is what you see if you look at a single-security chart without a benchmark.

---

## Key findings

**1. Sector allocation, not security selection, explains KO's underperformance.**

From 2013 to 2026, KO returned 268% against SPY's 560%, a shortfall of 292 percentage points. Over the same window the consumer staples sector ETF (XLP) returned 243%, a shortfall of 317 points. KO therefore *outperformed its own sector by 25 points* while badly lagging the index.

Full-period decomposition: XLP/SPY = 0.849, KO/XLP = 0.951. The sector effect dominates the selection effect by roughly 3:1.

Benchmarking a single security against a broad index alone conflates sector allocation with security selection and will systematically misattribute one to the other.

**2. Performance rankings are highly sensitive to start date.**

![Period sensitivity](ko_period_sensitivity.png)

Identical data, identical assets, two start dates. XLP ranks second of three when measured from 2000 (+613%) and last of three when measured from 2013 (+243%). Any performance comparison that does not state its measurement window is uninterpretable.

**3. Absolute price charts conceal relative performance.**

KO returned 578% on a total-return basis from 2000 to 2026. SPY returned 740%. A dollar in KO ended roughly 19% below a dollar in the index, despite a price chart that reads as unambiguous success.

**4. KO's relative performance is countercyclical.**

Outperformance concentrated in the 2000–2003 and 2008–2012 drawdowns; underperformance during the 2004–2007 and 2013–2026 advances. The defensive profile is visible directly in the relative strength series rather than inferred from the sector label.

**5. Visual chart reading understates signal frequency by a large margin.**

A 50-day SMA crossing rule generates approximately 20 signals per year on KO. Visual estimation from a compressed 26-year chart produced counts roughly 75% below the programmatic count (17 estimated vs. 79 actual for 2004–2007; 21 vs. 76 for 2012–2015).

The crossing rate is also stable across regimes — 79 crossings in the range-bound 2004–2007 window versus 76 in the trending 2012–2015 window. Whatever distinguishes a favorable period for a trend-following rule, it is not signal frequency.

**6. Dividend adjustment materially distorts price-based signals.**

On the dividend-adjusted series, KO's January 2000 close appears as $13.44; the split-adjusted, dividend-unadjusted close was $28.19. Roughly 52% of the apparent Y2K price level is cumulative dividend adjustment. Any breakout or new-high rule computed on a back-adjusted total return series will fire far more often than the trader-observable price history would have permitted.

Signal generation and return measurement therefore require separate series.

---

## Documented predictions and revisions

Predictions were recorded before each test. Three of four were falsified.

| Prediction | Outcome | Revision |
|---|---|---|
| KO's 2023 drawdown was driven by the regional banking crisis | Wrong. No transmission channel exists between regional bank failures and a consumer staple. The 2023 weakness reflects staples underperformance during the AI-led megacap rally. | Attribution requires an identified mechanism, not temporal coincidence. |
| KO would outperform SPY, 2000–2026 | Wrong by 19 percentage points. | Prediction was based on brand reputation rather than valuation or return data. Business quality and investment return are distinct; KO's ~45x trailing earnings multiple in 1999 was the likely dominant driver of the shortfall. |
| XLP would beat SPY, 2013–2026 | Wrong. XLP lagged by 317 points. | Sector outperformance was front-loaded in 2000–2009 and fully eroded by 2025. |
| KO would lag XLP, 2013–2026 | Wrong. KO led XLP by 25 points. | Reversed the conclusion from KO-specific weakness to sector-driven weakness. |

Recording predictions in advance is what makes the measurement informative. Without a stated prior, any result can be rationalized after the fact.

---

## Reproduction

```bash
git clone https://github.com/Jpoveda11/ko-technical-analysis.git
cd ko-technical-analysis
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

Run scripts in order:

| Script | Output |
|---|---|
| `01_load_data.py` | Downloads KO daily OHLCV, writes `ko_raw.csv`, prints integrity checks |
| `02_plot_price.py` | Close price, log scale |
| `03_moving_average.py` | 50-day SMA overlay and crossing counts |
| `04_relative_strength.py` | KO vs SPY, total return, with relative strength panel |
| `05_sector_comparison.py` | KO vs SPY vs XLP, with sector decomposition |
| `06_period_sensitivity.py` | Two-panel start-date comparison |

`ko_raw.csv` is committed so the charts can be reproduced without re-querying the data source.

---

## Data and limitations

**Source.** Yahoo Finance via the `yfinance` package. This is an unofficial wrapper around undocumented endpoints, with no service guarantee and no published adjustment methodology. It is adequate for this exercise and would not be adequate for regulated work product.

**Benchmark caveat.** KO is itself a constituent of XLP, historically around 8–10% of the fund. The KO/XLP ratio is therefore biased toward 1.0, and KO's genuine outperformance against the remainder of the sector is somewhat larger than the 0.951 figure indicates.

**Not tested.** This study measures and attributes historical performance. It does not:

- backtest any trading rule
- test the statistical significance of any observed difference
- adjust returns for risk or volatility
- control for valuation, factor exposure, or currency
- establish causation for any attribution

A pre-registered hypothesis test was drafted for a breakout rule on KO — including non-overlap constraints, Bonferroni adjustment for multiple parameter values, an untouched holdout window, and a stated falsification condition — but was not executed. It is retained in `docs/` as an appendix.

---

## Tools

Python 3.12, pandas, matplotlib, yfinance.

*Educational exercise. Not investment advice, not a recommendation, and not a representation of any track record.*
