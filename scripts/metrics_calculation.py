import pandas as pd
import os

all_data = []

for file in os.listdir("data/csv_by_symbol"):
    df = pd.read_csv(f"data/csv_by_symbol/{file}")
    df["daily_return"] = df["Close"].pct_change()
    df["symbol"] = file.replace(".csv", "")
    all_data.append(df)

df = pd.concat(all_data)

returns = df.groupby("symbol")["Close"].agg(["first", "last"])
returns["yearly_return"] = (returns["last"] - returns["first"]) / returns["first"]

print("\nTOP 10 GAINERS")
print(returns.sort_values("yearly_return", ascending=False).head(10))

print("\nTOP 10 LOSERS")
print(returns.sort_values("yearly_return").head(10))
