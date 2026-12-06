# 🇳🇵 Nepal Job Market Intelligence System

## 1. Project Overview

The **Nepal Job Market Intelligence System** is a Python-based project that collects, cleans, stores, analyzes, and displays employment and professional opportunity information in Nepal.

The project uses two methods to collect data:

1. **API Data Collection:** Collects opportunity information from the Nepal Impact API.
2. **Web Scraping:** Uses Python Requests and BeautifulSoup to extract information from the Nepal Impact website.

The collected data is processed using Pandas, stored in CSV files and an SQLite database, and presented through an interactive Streamlit dashboard.

This project demonstrates practical skills in Python programming, web scraping, API data collection, data cleaning, database management, and data visualization.

## 2. Project Objectives

The main objectives are:

- Collect employment and professional opportunity information.
- Learn web scraping using BeautifulSoup.
- Understand how REST APIs work.
- Clean and organize data using Pandas.
- Store collected information in an SQLite database.
- Analyze opportunities by location, organization, type, and experience level.
- Create charts to understand patterns in the collected data.
- Build an interactive dashboard using Streamlit.
- Identify missing information and other data-quality issues.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Access websites and APIs |
| BeautifulSoup | Extract information from HTML pages |
| Pandas | Clean and process data |
| SQLite | Store structured data |
| Plotly | Create interactive charts |
| Streamlit | Build the dashboard |

## 4. Data Source

The project uses publicly accessible opportunity information from **Nepal Impact**.

- Website: https://nepalimpact.org/opportunities
- API: https://nepalimpact.org/api/v1

The collected information depends on what is available from the source during each collection run.

The dataset represents only the opportunities collected for this project. It does not represent the entire employment market of Nepal.

## 5. Data Collection Methods

The project uses two separate data collection methods.

### A. API Data Collection

The API pipeline collects opportunity information from Nepal Impact.

Main file: `nepalimpact_api_test.py`

The API request uses a `limit` parameter of 55. This is a project-level limit selected to keep the initial dataset manageable for testing and analysis. It does not mean that 55 is the API's maximum capacity.

During the December 6, 2026 collection run, the API returned 49 records. The number of records may change in future collection runs.

The collected data is saved in:

`data/nepalimpact_jobs.csv`

### B. BeautifulSoup Web Scraping

The web scraping pipeline uses:

- Requests to download webpage content.
- BeautifulSoup to read and extract HTML information.
- `find()` and `find_all()` to locate opportunity details.
- Pandas to organize and save the collected information.

Main file: `scraper_bs4.py`

The scraper extracts information such as:

- Opportunity title
- Organization
- Location
- Opportunity type
- Displayed date label
- Opportunity URL
- Data source
- Collection timestamp

The scraped data is saved in:

`data/beautifulsoup_jobs.csv`

## 6. Data Validation

The project uses `validate_scraped_data.py` to check the quality of the scraped dataset.

The validation process checks:

- Total number of records
- Missing values
- Duplicate records
- Unique organizations
- Opportunity types
- Locations

### BeautifulSoup Scraping Results

The November 5, 2026 webpage snapshot produced the following results:

| Measurement | Result |
|---|---:|
| Extracted records | 40 |
| Missing values | 0 |
| Duplicate records | 0 |
| Unique organizations | 32 |
| Job opportunities | 38 |
| Contract opportunities | 1 |
| Consultancy opportunities | 1 |

These results describe one webpage snapshot. The results may change when the source website is updated.

## 7. API Data Cleaning and Analysis

The API processing workflow uses the following Python files:

| File | Purpose |
|---|---|
| `nepalimpact_api_test.py` | Collects data from the API |
| `clean_api_data.py` | Cleans and prepares the collected data |
| `database_api.py` | Saves the cleaned data in SQLite |
| `analysis_api.py` | Analyzes data and generates a chart |
| `analysis_api_all.py` | Generates additional analysis charts |
| `dashboard_api.py` | Displays the interactive dashboard |

### API Data Cleaning Results

The December 6, 2026 collection and cleaning run produced these results:

| Measurement | Result |
|---|---:|
| Original API records | 49 |
| Missing cells before cleaning | 115 |
| Records with at least one missing value | 49 |
| Duplicate records removed | 1 |
| Records without titles removed | 0 |
| Final cleaned records | 48 |
| Remaining missing cells after cleaning | 0 |

### Understanding Missing Values

There is a difference between missing cells and records with missing values:

- **Missing cells:** Counts individual fields that have no information.
- **Records with missing values:** Counts rows containing at least one missing field.

For example, if one record has three missing fields, it counts as three missing cells but only one record with missing values.

The cleaning process uses labels such as `Not specified` and `Not provided` when information is unavailable.

These labels help organize the dataset, but they do not mean that the original information was available or verified.

### Data Storage

The cleaned API dataset is saved in:

`data/cleaned_api_jobs.csv`

The database is saved in:

`data/nepalimpact_jobs.db`

The SQLite database contains a table named `jobs`.

## 8. Dashboard Features

The project includes an interactive dashboard developed using Streamlit.

The dashboard helps users explore the collected opportunity information.

### Main Features

- Total number of opportunities
- Number of organizations
- Number of locations
- On-site opportunity statistics
- Filter opportunities by location
- Filter opportunities by organization
- Filter by opportunity type
- Search by job title or organization
- Analyze opportunities by location
- View top organizations
- Analyze opportunity types
- Analyze experience levels
- Check application deadlines
- Analyze work arrangements
- View opportunity records in a table
- Download filtered records as a CSV file

### Application Deadline Analysis

The dashboard classifies application deadlines into four categories:

- **Expired:** The application deadline has already passed.
- **Due Within 7 Days:** The deadline is today or within the next seven days.
- **Due After 7 Days:** The deadline is more than seven days away.
- **Not Specified:** The deadline is missing or cannot be interpreted.

Deadline dates are processed using Nepal time (`Asia/Kathmandu`).

### Work Arrangement Data Quality

The dashboard uses the `remote_type` field provided by the API.

This information is not independently verified.

For example, an opportunity title may contain the word "Remote" while the API reports its work arrangement as `onsite`.

Therefore, work arrangement results should be understood as classifications provided by the data source, not independently confirmed employment conditions.

## 9. Project Structure

The main project files are organized as follows:

```text
Nepaljob/
│
├── data/
│   ├── nepalimpact_jobs.csv
│   ├── cleaned_api_jobs.csv
│   ├── beautifulsoup_jobs.csv
│   ├── nepalimpact_jobs.db
│   ├── location_analysis.html
│   ├── organization_analysis.html
│   ├── contract_type_analysis.html
│   ├── experience_level_analysis.html
│   ├── remote_analysis.html
│   └── remote_type_analysis.html
│
├── nepalimpact_api_test.py
├── scraper_bs4.py
├── validate_scraped_data.py
├── clean_api_data.py
├── database_api.py
├── analysis_api.py
├── analysis_api_all.py
├── dashboard_api.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** CSV files, the SQLite database, and HTML charts are generated when the corresponding scripts are run. Some generated files may not be included in the GitHub repository.

## 10. Installation and Execution

Follow these steps to download and run the project on your computer.

### Step 1: Clone the GitHub Repository

Open Command Prompt or a terminal and run:

```bash
git clone https://github.com/ali-p18/nepal-job-market-intelligence.git
cd nepal-job-market-intelligence
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 4: Install the Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run the BeautifulSoup Scraper

```bash
python scraper_bs4.py
```

### Step 6: Validate the Scraped Data

```bash
python validate_scraped_data.py
```

### Step 7: Run the API Data Collection and Processing Pipeline

Run these commands in order:

```bash
python nepalimpact_api_test.py
python clean_api_data.py
python database_api.py
```

### Step 8: Generate Analysis Charts

Run:

```bash
python analysis_api.py
python analysis_api_all.py
```

The generated HTML charts are saved in the `data` folder.

### Step 9: Run the Streamlit Dashboard

```bash
streamlit run dashboard_api.py
```

The terminal will display a local address. Open it in your web browser.

Usually, the address is:

`http://localhost:8501`

**Important:** The BeautifulSoup scraping workflow and API processing workflow are separate. The Streamlit dashboard reads the cleaned API data stored in the SQLite database.

## 11. Project Limitations

The project has some limitations:

- The BeautifulSoup scraper extracts information from the available webpage structure.
- The number of scraped records may change when the website is updated.
- The API may return different numbers of records in future collection runs.
- Some records may not contain complete information about location, experience level, contract type, or deadlines.
- Missing information is represented using labels such as `Not specified`.
- Work arrangement information comes from the API and is not independently verified.
- A displayed webpage date is not necessarily a verified application deadline.
- The project does not include every employment opportunity available in Nepal.
- Data collection depends on the availability and structure of the source website and API.

## 12. Ethical Considerations

This project is intended for educational and learning purposes.

The project uses publicly accessible opportunity information and should respect the source website's terms and conditions.

The data collection process uses HTTP requests with a basic request header and timeout.

The project does not attempt to bypass website access restrictions or collect private personal information.

Any future data collection should follow the website's applicable policies and access guidelines.

## 13. Future Improvements

The project can be improved in the future by:

- Adding more authorized job data sources.
- Supporting pagination where permitted.
- Scheduling automatic data collection where permitted.
- Improving duplicate detection.
- Improving missing-value handling.
- Adding skills and industry analysis.
- Improving geographic visualizations.
- Adding automated database updates.
- Improving dashboard filters and search features.
- Adding more detailed job-market reports.

## 14. Conclusion

The **Nepal Job Market Intelligence System** is a practical Python project that demonstrates how employment and professional opportunity information can be collected, cleaned, stored, analyzed, and visualized.

The project combines BeautifulSoup web scraping, API data collection, Pandas data processing, SQLite database management, Plotly charts, and a Streamlit dashboard.

Through this project, I gained practical experience in Python programming, data collection, data cleaning, database management, data analysis, and data visualization.

The project also helped me understand the importance of data validation, documentation, and responsible data collection.

It provides a foundation for further learning and future improvements in job-market data analysis.
