import argparse
import vectorbt as vbt
from .data_loaders import load_price_from_csv

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", default="AUDUSD=X")
    parser.add_argument("--interval", default="1m")
    parser.add_argument("--start", default="2026-01-07")
    parser.add_argument("--end", default="2026-01-15")
    parser.add_argument("--csv", default='data/examples/DAT_MT_AUDUSD_M1_202601.csv', help="Path to local processed CSV")
    parser.add_argument("--tp", type=float, default=0.001)
    parser.add_argument("--sl", type=float, default=0.001)
    parser.add_argument("--fees", type=float, default=0.0001)
    args = parser.parse_args()

    # Load price
    if args.csv:
        price = load_price_from_csv(args.csv)["price"]
    else:
        price = vbt.YFData.download(
            args.symbol,
            interval=args.interval,
            start=args.start,
            end=args.end
        ).get("Close").dropna()

    returns = price.pct_change()
    entries = returns > 0
    exits = returns < 0

    portfolio = vbt.Portfolio.from_signals(
        price,
        entries=entries,
        exits=exits,
        tp_stop=args.tp,
        sl_stop=args.sl,
        fees=args.fees,
        freq="1min"
    )

    print(portfolio.stats())

    fig = portfolio.plot()
    fig.show()



if __name__ == "__main__":
    main()
