import pandas as pd

def load_price_from_csv(path: str, col: str = "close") -> pd.Series:    
    df = pd.read_csv(
        path,
        sep=",",
        header=None,
        names=["date", "time", "open", "high", "low", "close", "tick_volume"],
        dtype={
            "date": "string",
            "time": "string",
            "open": "float64",
            "high": "float64",
            "low": "float64",
            "close": "float64",
            "tick_volume": "int64",
        },
    )

    # Combine date+time like "2025.12.01 00:00"
    ts = pd.to_datetime(df["date"] + " " + df["time"], format="%Y.%m.%d %H:%M", errors="raise")
    df = df.drop(columns=["date", "time"])
    df.insert(0, "timestamp", ts)
    df = df.set_index("timestamp").sort_index()
    df["price"] = df[col]
    return df


