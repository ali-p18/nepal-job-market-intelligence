
import pandas as pd

# Read API data
df = pd.read_csv("data/nepalimpact_jobs.csv")

print("Original records:", len(df))

# Remove duplicate jobs
df = df.drop_duplicates(
    subset=["title", "organization"]
)

# Remove rows without job title
df = df.dropna(subset=["title"])

# Remove extra spaces
for column in ["title", "organization", "location"]:
    df[column] = df[column].astype("string").str.strip()

# Keep missing values as clearly marked
df = df.fillna({
    "location": "Not specified",
    "remote_type": "Not specified",
    "contract_type": "Not specified",
    "experience_level": "Not specified",
    "deadline": "Not provided",
    "posted_date": "Not provided"
})

# Save cleaned data
df.to_csv("data/cleaned_api_jobs.csv", index=False)

print("Cleaning completed!")
print("Cleaned records:", len(df))
print("\nCleaned data preview:")
print(df[["title", "organization", "location"]].head())
