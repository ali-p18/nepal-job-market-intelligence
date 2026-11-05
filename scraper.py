
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Sample HTML for practising web scraping
html = """
<div class="job-listing">
    <h2>Python Developer</h2>
    <p class="company">ABC Technology</p>
    <p class="location">Kathmandu</p>
    <p class="salary">Rs. 30000-50000</p>
    <a href="https://example.com/job/1">View Job</a>
</div>

<div class="job-listing">
    <h2>Data Analyst</h2>
    <p class="company">XYZ Company</p>
    <p class="location">Lalitpur</p>
    <p class="salary">Rs. 25000-40000</p>
    <a href="https://example.com/job/2">View Job</a>
</div>

<div class="job-listing">
    <h2>Digital Marketing Intern</h2>
    <p class="company">Digital Nepal</p>
    <p class="location">Pokhara</p>
    <p class="salary">Not disclosed</p>
    <a href="https://example.com/job/3">View Job</a>
</div>
"""

# Convert HTML into a BeautifulSoup object
soup = BeautifulSoup(html, "html.parser")

# Find all job listings
job_listings = soup.find_all("div", class_="job-listing")

jobs = []

# Extract information from each job
for job in job_listings:

    title = job.find("h2").text.strip()
    company = job.find("p", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()
    salary = job.find("p", class_="salary").text.strip()
    job_url = job.find("a")["href"]

    jobs.append({
        "job_title": title,
        "company_name": company,
        "location": location,
        "salary": salary,
        "job_url": job_url
    })

# Convert the collected jobs into a DataFrame
df = pd.DataFrame(jobs)

print(df)

# Save data as CSV
df.to_csv("data/jobs.csv", index=False)

print("\nJob data saved successfully!")
