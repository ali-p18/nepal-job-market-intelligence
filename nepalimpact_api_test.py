
import requests
import pandas as pd
from datetime import datetime, timezone

# Nepal Impact API endpoint
url = "https://nepalimpact.org/api/v1/opportunities"

# Request parameters
params = {
    "type": "job",

    # Set a project-level collection limit of 55 records.
# This value was selected to keep the initial dataset
# manageable for testing and analysis.
# It does not represent the API's maximum available records.
"limit": 55
}

# Send API request with a 20-second timeout
response = requests.get(
    url,
    params=params,
    timeout=20
)

if response.status_code == 200:

    # Convert API response into JSON
    result = response.json()
    jobs = result["data"]

    # Convert job records into a Pandas DataFrame
    df = pd.DataFrame(jobs)

    # Select relevant information for job market analysis
    columns = [
        "title",
        "organization",
        "location",
        "remote_type",
        "contract_type",
        "experience_level",
        "deadline",
        "posted_date",
        "apply_url",
        "url",
        "status"
    ]

    df = df[columns]

    # Record the UTC timestamp when the data was collected
    df["collected_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    # Save collected job data as a CSV file
    df.to_csv(
        "data/nepalimpact_jobs.csv",
        index=False
    )

    # Display collection summary
    print("Job data saved successfully!")
    print("Total records:", len(df))
    print(df.head())

else:
    print("API request failed:", response.status_code)
    print("Error details:", response.text)
