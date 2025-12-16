import pandas as pd
import os

# paths
RETURNS_FILE = "data/yearly_returns.csv"
SECTOR_FILE = "data/sector_mapping.csv"
OUTPUT_DIR = "data/analysis_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# load data
returns_df = pd.read_csv(RETURNS_FILE)
sector_df = pd.read_csv(SECTOR_FILE)

# merge sector info
merged_df = pd.merge(returns_df, sector_df, on="Symbol", how="left")

# calculate sector-wise average return
sector_performance = (
    merged_df
    .groupby("Sector", as_index=False)["Yearly_Return"]
    .mean()
    .sort_values(by="Yearly_Return", ascending=False)
)

# save output
output_path = os.path.join(OUTPUT_DIR, "sector_performance.csv")
sector_performance.to_csv(output_path, index=False)

print("Sector-wise performance analysis completed successfully!")
