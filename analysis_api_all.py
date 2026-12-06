
import pandas as pd
import plotly.express as px
from pathlib import Path

# Load cleaned API data
df = pd.read_csv("data/cleaned_api_jobs.csv")

# Create output folder
Path("data").mkdir(exist_ok=True)

print("NEPAL JOB MARKET ANALYSIS")
print("-------------------------")
print("Total opportunities:", len(df))

# Columns to analyze
analysis_columns = {
    "location": "Job Opportunities by Location",
    "organization": "Job Opportunities by Organization",
    "contract_type": "Job Opportunities by Contract Type",
    "experience_level": "Job Opportunities by Experience Level",
    "remote_type": "Job Opportunities by Work Arrangement"
}

# Generate charts
for column, chart_title in analysis_columns.items():

    # Handle missing values
    values = df[column].fillna("Not specified").astype(str)

    # Count categories
    chart_data = (
        values.value_counts()
        .rename_axis(column)
        .reset_index(name="total_jobs")
    )

    print(f"\n{chart_title}")
    print(chart_data.to_string(index=False))

    # Create chart
    fig = px.bar(
        chart_data,
        x=column,
        y="total_jobs",
        title=chart_title,
        labels={
            column: column.replace("_", " ").title(),
            "total_jobs": "Number of Opportunities"
        },
        text="total_jobs"
    )

    fig.update_traces(textposition="outside")
    fig.update_layout(xaxis_tickangle=-30)

    # Save chart
    output_file = f"data/{column}_analysis.html"
    fig.write_html(output_file)

    print("Chart saved:", output_file)

print("\nALL API ANALYSIS CHARTS CREATED SUCCESSFULLY!")
