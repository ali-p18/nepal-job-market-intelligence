
import pandas as pd

# --------------------------------------------------
# 1. Load original API data
# --------------------------------------------------

df = pd.read_csv("data/nepalimpact_jobs.csv")

original_records = len(df)

print("DATA CLEANING REPORT")
print("=" * 45)
print("Original records:", original_records)


# --------------------------------------------------
# 2. Standardize text columns
# --------------------------------------------------

# Remove unnecessary spaces from important text fields.
text_columns = [
    "title",
    "organization",
    "location"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

    # Treat empty strings as missing values.
    df[column] = df[column].replace("", pd.NA)


# --------------------------------------------------
# 3. Check missing values before cleaning
# --------------------------------------------------

# Missing cells count every empty individual value.
missing_cells = int(df.isna().sum().sum())

# Missing records count each row only once,
# even if multiple columns contain missing values.
missing_records = int(df.isna().any(axis=1).sum())

print("\nMISSING VALUE REPORT")
print("-" * 45)
print("Total missing cells:", missing_cells)
print("Records with at least one missing value:", missing_records)


# --------------------------------------------------
# 4. Remove duplicate job postings
# --------------------------------------------------

# Identify duplicates using job title and organization.
duplicate_count = int(
    df.duplicated(subset=["title", "organization"]).sum()
)

df = df.drop_duplicates(
    subset=["title", "organization"]
)

print("\nDuplicate records removed:", duplicate_count)


# --------------------------------------------------
# 5. Remove records without job titles
# --------------------------------------------------

# A job title is essential for identifying a job posting.
missing_title_count = int(df["title"].isna().sum())

df = df.dropna(subset=["title"])

print("Records without job titles removed:", missing_title_count)


# --------------------------------------------------
# 6. Handle missing values
# --------------------------------------------------

# Missing information is preserved with clear labels
# instead of deleting otherwise useful job records.
missing_value_labels = {
    "location": "Not specified",
    "remote_type": "Not specified",
    "contract_type": "Not specified",
    "experience_level": "Not specified",
    "deadline": "Not provided",
    "posted_date": "Not provided"
}


# Convert columns to string type before filling missing values.
# This avoids datatype warnings when inserting text labels.
for column, label in missing_value_labels.items():
    df[column] = df[column].astype("string").fillna(label)



# --------------------------------------------------
# 7. Save cleaned dataset
# --------------------------------------------------

df.to_csv(
    "data/cleaned_api_jobs.csv",
    index=False
)


# --------------------------------------------------
# 8. Final cleaning summary
# --------------------------------------------------

remaining_missing_cells = int(df.isna().sum().sum())
remaining_missing_records = int(
    df.isna().any(axis=1).sum()
)

print("\nCLEANING SUMMARY")
print("=" * 45)
print("Original records:", original_records)
print("Duplicate records removed:", duplicate_count)
print("Records without titles removed:", missing_title_count)
print("Final cleaned records:", len(df))
print("Remaining missing cells:", remaining_missing_cells)
print("Records with remaining missing values:", remaining_missing_records)

print("\nCleaned data saved to: data/cleaned_api_jobs.csv")

print("\nCLEANED DATA PREVIEW")
print("-" * 45)
print(df[["title", "organization", "location"]].head())
