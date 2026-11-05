
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os

# Website URL
base_url = "https://nepalimpact.org"
url = base_url + "/opportunities"

# Download webpage
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

response.raise_for_status()
response.encoding = "utf-8"

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find opportunity cards
articles = soup.find_all("article")

jobs = []

for article in articles:

    # Extract opportunity title and link
    title_tag = article.find(
        "a",
        href=lambda href: href and href.startswith("/opportunities/")
    )

    if not title_tag:
        continue

    title = title_tag.get_text(" ", strip=True)
    opportunity_url = urljoin(
        base_url,
        title_tag.get("href")
    )

    # Extract organization and location
    organization_tag = article.find(
        "p",
        class_="text-sm"
    )

    organization = ""
    location = ""

    if organization_tag:
        organization_text = organization_tag.get_text(
            " ",
            strip=True
        )

        parts = organization_text.split(" · ", 1)

        organization = parts[0]

        if len(parts) > 1:
            location = parts[1]

    # Extract opportunity type
    type_tag = article.find(
        "span",
        class_="eyebrow"
    )

    opportunity_type = (
        type_tag.get_text(strip=True)
        if type_tag else "Not specified"
    )

    # Extract displayed date label
    date_tag = article.find(
        "span",
        class_="text-[11px]"
    )

    date_label = (
        date_tag.get_text(" ", strip=True)
        if date_tag else "Not specified"
    )

    # Save extracted record
    jobs.append({
        "title": title,
        "organization": organization,
        "location": location,
        "opportunity_type": opportunity_type,
        "date_label": date_label,
        "apply_url": opportunity_url,
        "source": "Nepal Impact HTML",
        "collected_at": pd.Timestamp.now(tz="Asia/Kathmandu")
    })

# Convert to DataFrame
df = pd.DataFrame(jobs)

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

# Save CSV
output_file = "data/beautifulsoup_jobs.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# Display results
print("\nWEB SCRAPING COMPLETED")
print("----------------------")

print("Total articles found:", len(articles))
print("Successfully extracted:", len(df))

print("\nExtracted columns:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head().to_string(index=False))

print("\nCSV saved successfully:", output_file)
