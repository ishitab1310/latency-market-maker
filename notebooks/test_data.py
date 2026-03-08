import pandas as pd

cols = [
    "trade_id",
    "price",
    "qty",
    "quote_qty",
    "timestamp",
    "is_buyer_maker",
    "is_best_match"
]

df = pd.read_csv(
    "data/BTCUSDT-trades-2019-03.csv",
    names=cols,
    header=None
)

print(df.head())
print("Rows:", len(df))