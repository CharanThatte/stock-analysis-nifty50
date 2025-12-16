import pandas as pd
import os

path = "data/csv_by_symbol"

for file in os.listdir(path):
    df = pd.read_csv(os.path.join(path, file))

    df.dropna(inplace=True)
    df["Date"] = pd.to_datetime(df["Date"])
    df.sort_values("Date", inplace=True)

    df.to_csv(os.path.join(path, file), index=False)
