
import pandas as pd
import sqlite3
import plotly.express as px

# Connect to database
connection = sqlite3.connect("data/nepalimpact_jobs.db")

try:
    # Read data
    df = pd.read_sql("SELECT * FROM jobs", connection)

    # Count remote work types
    print("Remote Work Types:")
    print(df["remote_type"].value_counts(dropna=False))

    # Replace missing values
    df["remote_type"] = (
        df["remote_type"]
        .fillna("Not specified")
        .astype(str)
    )

    # Prepare chart data
    remote_counts = (
        df["remote_type"]
        .value_counts()
        .reset_index()
    )

    remote_counts.columns = ["remote_type", "total_jobs"]

    # Check chart data
    print("\nChart Data:")
    print(remote_counts)
    print("\nData Types:")
    print(remote_counts.dtypes)

    # Create chart
    fig = px.bar(
        remote_counts,
        x="remote_type",
        y="total_jobs",
        title="Job Opportunities by Work Arrangement",
        labels={
            "remote_type": "Work Arrangement",
            "total_jobs": "Number of Opportunities"
        },
        text="total_jobs"
    )

    fig.update_traces(textposition="outside")

    # Save chart
    fig.write_html("data/remote_analysis.html")

    print("\nRemote work chart created successfully!")
    print("Saved at: data/remote_analysis.html")

finally:
    connection.close()
