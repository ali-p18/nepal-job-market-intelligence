
import pandas as pd

df = pd.read_csv("data/nepalimpact_jobs.csv")

print("\n--- DATASET OVERVIEW ---")
print("Total jobs:", len(df))
print("Total columns:", len(df.columns))

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE JOBS ---")
print(df.duplicated(subset=["title", "organization"]).sum())

print("\n--- JOB LOCATIONS ---")
print(df["location"].value_counts(dropna=False))

print("\n--- JOB STATUS ---")
print(df["status"].value_counts(dropna=False))

print("\n--- JOB TITLES ---")
print(df[["title", "organization"]].to_string(index=False))
