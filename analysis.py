
import pandas as pd
import plotly.express as px

# Step 1: Read cleaned job data
df = pd.read_csv("data/cleaned_jobs.csv")

# Step 2: Count total jobs
print("TOTAL JOBS:", len(df))

# Step 3: Count jobs by location
print("\nJOBS BY LOCATION:")

location_counts = df["location"].value_counts()
print(location_counts)

# Step 4: Count jobs by company
print("\nJOBS BY COMPANY:")

company_counts = df["company_name"].value_counts()
print(company_counts)

# Step 5: Find the most common job titles
print("\nPOPULAR JOB TITLES:")

title_counts = df["job_title"].value_counts()
print(title_counts)

# Step 6: Count jobs with disclosed salaries
salary_count = (
    df["salary"].str.lower() != "not disclosed"
).sum()

print("\nJOBS WITH DISCLOSED SALARIES:", salary_count)

# Step 7: Create a location chart
chart_data = location_counts.reset_index()
chart_data.columns = ["Location", "Number of Jobs"]

fig = px.bar(
    chart_data,
    x="Location",
    y="Number of Jobs",
    title="Job Vacancies by Location",
    text="Number of Jobs"
)

# Step 8: Save chart
fig.write_html("data/location_chart.html")

print("\nAnalysis completed successfully!")
print("Location chart saved successfully!")
