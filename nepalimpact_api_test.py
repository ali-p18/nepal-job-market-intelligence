
import requests
import pandas as pd
from datetime import datetime, timezone

url = "https://nepalimpact.org/api/v1/opportunities"

params = {
    "type": "job",
    "limit": 55
}

response = requests.get(url, params=params, timeout=20)

if response.status_code == 200:

    result = response.json()
    jobs = result["data"]

    df = pd.DataFrame(jobs)

    # Select useful information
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

    # Save the data
    df["collected_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    df.to_csv(
        "data/nepalimpact_jobs.csv",
        index=False
    )

    print("Job data saved successfully!")
    print("Total records:", len(df))
    print(df.head())

else:
    print("API request failed:", response.status_code)
