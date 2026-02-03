import vectorbt as vbt
from .data_loaders import load_price_from_csv

def long_only(price,tp,sl,fees):

    returns = price.pct_change()
    entries = returns > 0

    portfolio = vbt.Portfolio.from_signals(
        price,
        entries=entries,
        # exits=exits,
        tp_stop=tp,
        sl_stop=sl,
        fees=fees,
        freq="1min"
    )

    print(portfolio.stats())

    fig = portfolio.plot()
    fig.show()


