import pandas as pd
import os

INPUT_FILE = "data/yearly_returns.csv"
OUTPUT_DIR = "data/analysis_outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# ✅ Ensure numeric
df["Yearly_Return"] = (
    df["Yearly_Return"]
    .astype(str)
    .str.replace("%", "", regex=False)
)

df["Yearly_Return"] = pd.to_numeric(df["Yearly_Return"], errors="coerce")

# 🔍 DEBUG CHECK (IMPORTANT)
print(df)

# ✅ Volatility proxy = absolute yearly return
volatility = (
    df.assign(Volatility=df["Yearly_Return"].abs())
      .groupby("Symbol")["Volatility"]
      .mean()
      .reset_index()
)

top_10_volatile = volatility.sort_values(
    by="Volatility", ascending=False
).head(10)

output_path = os.path.join(OUTPUT_DIR, "top_10_volatile_stocks.csv")
top_10_volatile.to_csv(output_path, index=False)

print("Volatility analysis completed successfully!")
