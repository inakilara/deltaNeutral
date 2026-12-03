"""Bar chart of yearly USD returns for the main phase-5 portfolios.

    python scripts/plot_yearly.py   -> reports/phase5/yearly_returns.png

Reads reports/phase5/portfolios_by_year.csv (written by scripts/run_phase5.py).
"""
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "reports", "phase5", "portfolios_by_year.csv")
OUT = os.path.join(ROOT, "reports", "phase5", "yearly_returns.png")

SERIES = [  # (row in the CSV, legend label)
    ("A2 perpetual carry", "A2  perpetual funding carry (core)"),
    ("A1 30d cash-and-carry", "A1  30-day cash-and-carry"),
    ("A2 + C1 overlay (50% margin)", "A2 + C1  short-straddle overlay"),
]
COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]  # same order as optXRP figures
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e6e5e0", "#fcfcfb"


def main():
    df = pd.read_csv(SRC, index_col=0)
    years = list(df.columns)
    x = np.arange(len(years))
    w = 0.26
    fig, ax = plt.subplots(figsize=(10, 5), facecolor=SURFACE)
    ax.set_facecolor(SURFACE)
    for i, ((row, label), color) in enumerate(zip(SERIES, COLORS)):
        vals = 100 * df.loc[row, years].astype(float).values
        ax.bar(x + (i - 1) * w, vals, width=w - 0.03, color=color, label=label, zorder=2)
    ax.axhline(0, color=INK2, linewidth=0.8, zorder=3)
    ax.set_xticks(x, [y if y != "2026" else "2026\n(to Oct)" for y in years])
    ax.set_ylabel("USD return in the year (%)", color=INK2)
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=INK2, length=0)
    ax.legend(frameon=False, loc="upper right", fontsize=10, labelcolor=INK)
    ax.set_title("BTC delta-neutral carry on Deribit: yearly backtest return, net of costs\n"
                 "options mid ± 0.001 BTC, futures and perpetual 4 bps; 2020-01 to 2026-10",
                 loc="left", color=INK, fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT, dpi=110, facecolor=SURFACE)
    print("->", OUT)


if __name__ == "__main__":
    main()
