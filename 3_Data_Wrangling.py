import pandas as pd

print("Loading API dataset...")

df = pd.read_csv("spacex_api_data.csv")

print("Cleaning dataset...")

df = df.dropna()

df["success"] = df["success"].astype(int)

df.to_csv("spacex_cleaned.csv", index=False)

print("Clean dataset saved as spacex_cleaned.csv")