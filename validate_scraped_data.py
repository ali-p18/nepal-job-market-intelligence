
import pandas as pd

# Load BeautifulSoup scraped data
df = pd.read_csv("data/beautifulsoup_jobs.csv")

print("========== DATA QUALITY REPORT ==========")

# Total records
print("\nTotal records:", len(df))

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate records:",
      df.duplicated(subset=["title", "organization"]).sum())

# Unique organizations
print("\nUnique organizations:",
      df["organization"].nunique())

# Opportunity types
print("\nOpportunity types:")
print(df["opportunity_type"].value_counts())

# Locations
print("\nLocations:")
print(df["location"].value_counts())

# First five records
print("\nFirst five records:")
print(df.head().to_string(index=False))

print("\nData validation completed!")
