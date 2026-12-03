# deltaNeutral

Study of yield-like strategies with low or no market risk (carry, arbitrage, delta-neutral premium) on Deribit's
BTC inverse instruments: options, dated futures and the perpetual. Backtested on hourly history.

Start with [documents/README.md](documents/README.md): plan, idea catalogue, backtest framework, test designs and
data notes. Results and recommendation: [documents/results_summary.md](documents/results_summary.md).

## Results at a glance

Backtest, 2020-01-01 → 2026-10-25, USD returns on USD capital, net of costs (options mid ± 0.001 BTC, futures and
perpetual 4 bps). 14 ideas catalogued and 13 tested, each with kill criteria written before it was run.

- **Best risk-adjusted yield: the perpetual funding carry** (long BTC, short the same USD notional of
  BTC-PERPETUAL). 7.3 %/yr, vol 1.4 %, max drawdown −4.0 %; worst year 2022 at −2.2 %.
- **The cash-and-carry on dated futures** earns 6.2–6.3 %/yr with the rate known at entry. Its daily P&L has a
  correlation of only 0.16 with the funding carry, and a 50/50 mix cut the worst year to −0.9 %.
- **The only positive option premium is the 30-day delta-hedged short straddle:** +2.2 %/yr as an overlay, with
  crash weeks of −4 to −6 %. Earned in 2020–22, about flat since 2023. Not a low-risk yield.
- **Killed:** put–call parity, box and jelly-roll arbitrage (no edge after costs at hourly resolution), funding vs
  basis timing, futures calendars, IV calendars and skew trades.
- **Yields are falling.** Every carry source peaked in 2021; in 2025–26 the best low-risk yield is about 2–6 %/yr,
  close to a USD money-market rate.
- **Not modelled:** exchange and counterparty risk, liquidation and portfolio margin, intra-hour execution.

![Yearly backtest return of the funding carry, the cash-and-carry and the carry plus straddle overlay](reports/phase5/yearly_returns.png)

## Data

No data ships with the repository, and the raw datasets used in the study are not redistributed. To rerun it,
provide your own hourly data in the layout below and set the environment variable `SHARED_DATA` to its folder.
One public route to the option chain is to rebuild it from Deribit's public trade history and API (as
[marketSampler's `data/fetch_deribit.py`](https://github.com/inakilara/marketSampler/blob/main/data/fetch_deribit.py)
does for BTC). Results should be close to the published ones, not identical. [documents/04_data_notes.md](documents/04_data_notes.md) describes
the coverage of the datasets used and the problems found in them.

| Path under `$SHARED_DATA` | Content |
|---|---|
| `option-chain/option_chain_hourly.parquet` | BTC option chain, one row per option per hour: `bid`, `ask`, `markPrice` (BTC), IVs, `underlyingPrice`, `indexPrice`, `bidVolume`, `askVolume` |
| `deribit-futures/deribit_BTC_perpetual_1h.parquet` | BTC-PERPETUAL hourly OHLCV |
| `deribit-futures/deribit_BTC_perpetual_funding_1h.parquet` | `interest_1h`, `interest_8h`, `index_price` |
| `deribit-futures/deribit_BTC_futures_1h.parquet` | hourly OHLCV of dated futures, live and expired |

Deribit's public API serves the perpetual, funding and futures history directly.

**Rebuild the cache:** `python scripts/build_cache.py` writes the derived panels to `data/cache/` (git-ignored).
The phase runners (`scripts/run_phase*.py`) read only from there. `scripts/plot_yearly.py` redraws the figure above
from `reports/phase5/portfolios_by_year.csv`.

## Environment

Python 3.12, `requirements.txt`.

```
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt      # Windows: .venv\Scripts\python.exe
```
