
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Nepal Job Market Dashboard",
    page_icon="💼",
    layout="wide"
)

# Dashboard heading
st.title("🇳🇵 Nepal Job Market Intelligence")
st.write("Explore job opportunities in Nepal.")

# Connect to database
connection = sqlite3.connect("data/jobs.db")

df = pd.read_sql("SELECT * FROM jobs", connection)

connection.close()

# Dashboard statistics
col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(df))
col2.metric("Companies", df["company_name"].nunique())
col3.metric("Locations", df["location"].nunique())

st.divider()

# Search jobs
st.subheader("Search Job Vacancies")

search = st.text_input("Enter job title or company name")

if search:
    df = df[
        df["job_title"].str.contains(search, case=False, na=False)
        | df["company_name"].str.contains(search, case=False, na=False)
    ]

# Display jobs
st.subheader("Available Jobs")
st.dataframe(df, use_container_width=True)

st.divider()

# Job location chart
st.subheader("Jobs by Location")

location_data = df["location"].value_counts().reset_index()
location_data.columns = ["Location", "Jobs"]

fig = px.bar(
    location_data,
    x="Location",
    y="Jobs",
    title="Job Vacancies by Location"
)

st.plotly_chart(fig, width="stretch")

# Download jobs
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Job Data",
    data=csv,
    file_name="nepal_jobs.csv",
    mime="text/csv"
)
