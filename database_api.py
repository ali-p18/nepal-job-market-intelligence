
import pandas as pd
import sqlite3

# Read cleaned API data
df = pd.read_csv("data/cleaned_api_jobs.csv")

# Connect to SQLite database
connection = sqlite3.connect("data/nepalimpact_jobs.db")

# Save data into database
df.to_sql(
    "jobs",
    connection,
    if_exists="replace",
    index=False
)

print("Data successfully saved to SQLite!")

# Check total records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_jobs FROM jobs",
    connection
)

print("\nTotal jobs in database:")
print(result)

# Display first five records
preview = pd.read_sql(
    "SELECT title, organization, location FROM jobs LIMIT 5",
    connection
)

print("\nDatabase preview:")
print(preview)

connection.close()
