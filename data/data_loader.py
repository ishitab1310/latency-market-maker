import pandas as pd


class TradeDataLoader:

    def __init__(self, path):

        cols = [
            "trade_id",
            "price",
            "qty",
            "quote_qty",
            "timestamp",
            "is_buyer_maker",
            "is_best_match"
        ]

        self.df = pd.read_csv(path, names=cols, header=None)

        self.idx = 0

    def next_trade(self):

        if self.idx >= len(self.df):
            return None

        row = self.df.iloc[self.idx]

        self.idx += 1

        return {
            "price": float(row.price),
            "qty": float(row.qty),
            "is_sell": bool(row.is_buyer_maker)
        }