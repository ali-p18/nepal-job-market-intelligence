
import pandas as pd
import sqlite3

# Step 1: Read cleaned job data
df = pd.read_csv("data/cleaned_jobs.csv")

# Step 2: Connect to SQLite database
connection = sqlite3.connect("data/jobs.db")

# Step 3: Store job data in a database table
df.to_sql("jobs", connection, if_exists="replace", index=False)

print("Job data saved to database successfully!")

# Step 4: Read data from database
result = pd.read_sql("SELECT * FROM jobs", connection)

print("\nJobs stored in database:")
print(result)

# Step 5: Close database connection
connection.close()
