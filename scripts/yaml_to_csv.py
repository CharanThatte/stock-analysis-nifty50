import yaml
import os
import pandas as pd

input_dir = "data/raw_yaml"
output_dir = "data/csv_by_symbol"

os.makedirs(output_dir, exist_ok=True)

for file in os.listdir(input_dir):
    if file.endswith(".yaml"):
        with open(os.path.join(input_dir, file), "r") as f:
            data = yaml.safe_load(f)

        for symbol, records in data.items():
            df = pd.DataFrame(records)
            df["Symbol"] = symbol

            csv_path = os.path.join(output_dir, f"{symbol}.csv")
            df.to_csv(csv_path, mode="a", index=False,
                      header=not os.path.exists(csv_path))
