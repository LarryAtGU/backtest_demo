import vectorbt as vbt
from .data_loaders import load_price_from_csv

def long_short(price,tp,sl,fees):

    returns = price.pct_change()
    threshold = 0.001  # +1% (use 0.0001 for 0.01%)

    long_entries = returns > threshold
    short_entries = returns < -threshold

    # # Optional: close on opposite signal (recommended to avoid overlapping)
    # long_exits = short_entries
    # short_exits = long_entries

    # 3) TP / SL (same for both)
    tp = 0.001   # +0.10%
    sl = 0.001   # -0.10%
    fees = 0.0001

    # 4) Backtest (long + short)
    portfolio = vbt.Portfolio.from_signals(
        price,
        entries=long_entries,
        short_entries=short_entries,
        tp_stop=tp,
        sl_stop=sl,
        fees=fees,
        freq="1min"
    )

    print(portfolio.stats())

    fig = portfolio.plot()
    fig.show()


