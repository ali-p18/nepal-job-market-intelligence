
import pandas as pd

# Step 1: Read the collected job data
df = pd.read_csv("data/jobs.csv")

print("Original Data:")
print(df)

# Step 2: Remove duplicate jobs
df = df.drop_duplicates(
    subset=["job_title", "company_name"]
)

# Step 3: Remove jobs without a title
df = df.dropna(subset=["job_title"])

# Step 4: Remove extra spaces
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Step 5: Fill empty values
df = df.fillna("Not Available")

# Step 6: Save cleaned data
df.to_csv("data/cleaned_jobs.csv", index=False)

print("\nCleaned Data:")
print(df)

print("\nData cleaning completed successfully!")
