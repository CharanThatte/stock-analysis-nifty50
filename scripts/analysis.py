import pandas as pd
import os

# paths
INPUT_FILE = "data/yearly_returns.csv"
OUTPUT_DIR = "data/analysis_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# read data
df = pd.read_csv(INPUT_FILE)

# sort descending for gainers
top_10_gainers = df.sort_values(
    by="Yearly_Return", ascending=False
).head(10)

# sort ascending for losers
top_10_losers = df.sort_values(
    by="Yearly_Return", ascending=True
).head(10)

# save files
top_10_gainers.to_csv(
    f"{OUTPUT_DIR}/top_10_gainers.csv", index=False
)
top_10_losers.to_csv(
    f"{OUTPUT_DIR}/top_10_losers.csv", index=False
)

print("Top 10 Gainers & Losers files created successfully!")
