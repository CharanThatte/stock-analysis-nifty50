import pandas as pd
import os

INPUT_FILE = "data/yearly_returns.csv"
OUTPUT_DIR = "data/analysis_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# load data
df = pd.read_csv(INPUT_FILE)

# rename column for clarity
df.rename(columns={"Yearly_Return": "Cumulative_Return"}, inplace=True)

# get top 5 stocks
top_5 = df.sort_values(
    by="Cumulative_Return",
    ascending=False
).head(5)

# save output
output_path = os.path.join(
    OUTPUT_DIR, "top_5_cumulative_returns.csv"
)

top_5.to_csv(output_path, index=False)

print("Cumulative return analysis completed successfully!")
