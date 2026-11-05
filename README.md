# Nepal Job Market Intelligence System

## 1. Project Overview

The **Nepal Job Market Intelligence System** is a Python-based project that collects, processes, analyzes, and visualizes employment and professional opportunities in Nepal.

The project uses two data collection approaches:
- **API-based collection:** Retrieves opportunity data from the Nepal Impact API.
- **HTML web scraping:** Uses Requests and BeautifulSoup to extract opportunity information from the Nepal Impact opportunities webpage.

The collected information is stored in CSV files and analyzed to identify patterns in job locations, organizations, opportunity types, and other available attributes.

## 2. Project Objectives

- Collect employment and professional opportunity data from online sources.
- Practice HTML web scraping using BeautifulSoup.
- Clean and organize collected datasets using Pandas.
- Store opportunity data using SQLite.
- Analyze job-market information.
- Visualize results through charts and a Streamlit dashboard.
- Support understanding of employment opportunities in Nepal.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Download webpage HTML and access APIs |
| BeautifulSoup | Extract information from HTML |
| Pandas | Data cleaning and processing |
| SQLite | Database storage |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |

## 4. Data Source

**Nepal Impact**
- Website: https://nepalimpact.org/opportunities
- API: https://nepalimpact.org/api/v1

The project uses publicly accessible opportunity information from Nepal Impact.

## 5. Data Collection Methods

### A. API-Based Collection

The API pipeline retrieves opportunity information and saves it into CSV format.

Main file: `nepalimpact_api_test.py`

### B. BeautifulSoup HTML Scraping

The HTML scraping pipeline uses:
- Requests to download webpage content.
- BeautifulSoup to parse HTML.
- `find_all()` and `find()` to locate opportunity information.
- Pandas to organize and export the extracted records.

Main file: `scraper_bs4.py`

The scraper extracts:
- Opportunity title
- Organization
- Location
- Opportunity type
- Displayed date label
- Opportunity URL
- Data source
- Collection timestamp

Output: `data/beautifulsoup_jobs.csv`

## 6. Data Validation

The file `validate_scraped_data.py` checks:
- Total number of records
- Missing values
- Duplicate records
- Unique organizations
- Opportunity types
- Locations

### HTML Scraping Results

The November 5, 2026 webpage snapshot produced:

| Measurement | Result |
|---|---:|
| Extracted records | 40 |
| Missing values | 0 |
| Duplicate records | 0 |
| Unique organizations | 32 |
| Job opportunities | 38 |
| Contract opportunities | 1 |
| Consultancy opportunities | 1 |

These results represent one collected webpage snapshot, not the entire Nepal job market.

## 7. API Data Processing and Analysis

The API pipeline includes:

- `clean_api_data.py` – cleans API-collected data.
- `database_api.py` – stores API data in SQLite.
- `analysis_api.py` – performs analysis and generates charts.
- `dashboard_api.py` – displays the interactive dashboard.

The API collection previously returned 55 records.

## 8. Dashboard Features

The Streamlit dashboard provides:
- Job and opportunity overview
- Location filtering
- Organization filtering
- Contract-type filtering
- Keyword search
- Opportunity distribution charts
- Experience-level analysis
- Remote-work analysis
- Application deadline status overview
- Opportunity table
- CSV download option

## 9. Project Structure

```text
Nepaljob/
│
├── data/
│   ├── nepalimpact_jobs.csv
│   ├── cleaned_api_jobs.csv
│   ├── beautifulsoup_jobs.csv
│   └── nepalimpact_jobs.db
│
├── nepalimpact_api_test.py
├── scraper_bs4.py
├── validate_scraped_data.py
├── clean_api_data.py
├── database_api.py
├── analysis_api.py
├── dashboard_api.py
├── requirements.txt
├── README.md
└── .gitignore
```

Additional files from earlier development may also be present.

## 10. Installation and Execution

### Step 1: Clone the project

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Nepaljob
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the environment (Windows CMD)

```cmd
venv\Scripts\activate.bat
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the BeautifulSoup scraper

```bash
python scraper_bs4.py
```

### Step 6: Validate scraped data

```bash
python validate_scraped_data.py
```

### Step 7: Run the API collection pipeline

```bash
python nepalimpact_api_test.py
python clean_api_data.py
python database_api.py
python analysis_api.py
```

### Step 8: Run the dashboard

```bash
streamlit run dashboard_api.py
```

Open the local URL displayed in the terminal.

## 11. Limitations

- The HTML scraper currently extracts records from one opportunities webpage snapshot.
- The number of extracted records may change when the source website is updated.
- Some API records may not contain complete information about experience level, contract type, or deadlines.
- The displayed HTML date label is not treated as a verified application deadline.
- The project does not represent every employment opportunity available in Nepal.
- Data collection depends on the availability and structure of the source website and API.

## 12. Ethical Considerations

The project uses publicly accessible opportunity information and should respect the source website's terms and conditions.

It uses a basic request header and timeout. It does not attempt to bypass access restrictions or collect private personal information. Further collection should follow the website's applicable policies.

## 13. Future Improvements

- Integrate additional authorized job data sources.
- Support pagination and scheduled data collection where permitted.
- Improve duplicate detection across data sources.
- Add more detailed skills and industry analysis.
- Improve geographic visualization.
- Develop automated data updates.

## 14. Conclusion

The Nepal Job Market Intelligence System demonstrates practical applications of Python, API data collection, BeautifulSoup web scraping, data cleaning, database storage, data analysis, and interactive visualization.

The project provides a foundation for exploring employment and professional opportunity trends in Nepal.