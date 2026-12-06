import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Nepal Job Market Intelligence",
    page_icon="📊",
    layout="wide"
)

# Connect to database
connection = sqlite3.connect("data/nepalimpact_jobs.db")
df = pd.read_sql("SELECT * FROM jobs", connection)
connection.close()

# Prepare missing values
columns_to_prepare = [
    "location",
    "organization",
    "contract_type",
    "experience_level",
    "remote_type"
]

for column in columns_to_prepare:
    df[column] = df[column].fillna("Not specified").astype(str)
    # Deadline analysis
today = pd.Timestamp.now(tz="Asia/Kathmandu").normalize().tz_localize(None)

df["deadline_date"] = pd.to_datetime(
    df["deadline"],
    errors="coerce",
    format="mixed",
    utc=True
)

df["deadline_date"] = (
    df["deadline_date"]
    .dt.tz_convert("Asia/Kathmandu")
    .dt.tz_localize(None)
    .dt.normalize()
)


def classify_deadline(deadline):
    """
    Classify job opportunities based on their application deadlines.

    Categories:
    - Expired: Deadline has already passed.
    - Due within 7 days: Deadline is today or within the next 7 days.
    - Due after 7 days: Deadline is more than 7 days away.
    - Not specified: Deadline is missing or invalid.
    """

    if pd.isna(deadline):
        return "Not specified"

    elif deadline < today:
        return "Expired"

    elif deadline <= today + pd.Timedelta(days=7):
        return "Due within 7 days"

    else:
        return "Due after 7 days"


df["deadline_status"] = df["deadline_date"].apply(classify_deadline)


# Dashboard heading
st.title("🇳🇵 Nepal Job Market Intelligence Dashboard")
st.write("Explore job and other opportunity information collected from Nepal Impact API.")
st.caption(
    f"Dataset: {len(df)} records currently loaded from the database."
)

# Sidebar filters
st.sidebar.header("Filter Opportunities")

locations = sorted(df["location"].unique())
selected_locations = st.sidebar.multiselect(
    "Select Location",
    locations,
    default=locations
)

organizations = sorted(df["organization"].unique())
selected_organizations = st.sidebar.multiselect(
    "Select Organization",
    organizations,
    default=organizations
)

contract_types = sorted(df["contract_type"].unique())
selected_contracts = st.sidebar.multiselect(
    "Select Opportunity Type",
    contract_types,
    default=contract_types
)

# Search opportunities
search_query = st.sidebar.text_input(
    "Search by Job Title or Organization"
)

# Apply filters
if search_query.strip():

    # Split multiple keywords using commas
    search_terms = [
        term.strip()
        for term in search_query.split(",")
        if term.strip()
    ]

    # Find matching opportunities
    search_matches = pd.Series(False, index=df.index)

    for term in search_terms:
        search_matches |= (
            df["title"].fillna("").astype(str).str.contains(
                term, case=False, na=False, regex=False
            ) |
            df["organization"].fillna("").astype(str).str.contains(
                term, case=False, na=False, regex=False
            )
        )

else:
    search_matches = pd.Series(True, index=df.index)

# Combine all filters
filtered_df = df[
    (df["location"].isin(selected_locations)) &
    (df["organization"].isin(selected_organizations)) &
    (df["contract_type"].isin(selected_contracts)) &
    search_matches
]
# Main metrics
st.subheader("Opportunity Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Opportunities", len(filtered_df))
col2.metric("Organizations", filtered_df["organization"].nunique())
col3.metric("Locations", filtered_df["location"].nunique())
col4.metric("On-site Opportunities", 
            (filtered_df["remote_type"] == "onsite").sum())
# Deadline overview
st.subheader("Application Deadline Overview")


deadline_col1, deadline_col2, deadline_col3, deadline_col4 = st.columns(4)

deadline_col1.metric(
    "Expired",
    (filtered_df["deadline_status"] == "Expired").sum()
)

deadline_col2.metric(
    "Due Within 7 Days",
    (filtered_df["deadline_status"] == "Due within 7 days").sum()
)

deadline_col3.metric(
    "Due After 7 Days",
    (filtered_df["deadline_status"] == "Due after 7 days").sum()
)

deadline_col4.metric(
    "Not Specified",
    (filtered_df["deadline_status"] == "Not specified").sum()
)

if filtered_df.empty:
    st.warning("No opportunities match your selected filters.")
else:
    # Charts
    st.subheader("Opportunity Analysis")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        location_counts = (
            filtered_df["location"]
            .value_counts()
            .reset_index()
        )
        location_counts.columns = ["Location", "Opportunities"]

        fig1 = px.bar(
            location_counts,
            x="Location",
            y="Opportunities",
            title="Job Opportunities by Location",
            text="Opportunities"
        )
        st.plotly_chart(fig1, width="stretch")

    with chart_col2:
        organization_counts = (
            filtered_df["organization"]
            .value_counts()
            .head(10)
            .reset_index()
        )
        organization_counts.columns = ["Organization", "Opportunities"]

        fig2 = px.bar(
            organization_counts,
            x="Opportunities",
            y="Organization",
            orientation="h",
            title="Top 10 Hiring Organizations",
            text="Opportunities"
        )
        st.plotly_chart(fig2, width="stretch")

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        type_counts = (
            filtered_df["contract_type"]
            .value_counts()
            .reset_index()
        )
        type_counts.columns = ["Opportunity Type", "Count"]

        fig3 = px.pie(
            type_counts,
            names="Opportunity Type",
            values="Count",
            title="Opportunities by Type"
        )
        st.plotly_chart(fig3, width="stretch")

    with chart_col4:
        experience_counts = (
            filtered_df["experience_level"]
            .value_counts()
            .reset_index()
        )
        experience_counts.columns = ["Experience Level", "Count"]

        fig4 = px.bar(
            experience_counts,
            x="Experience Level",
            y="Count",
            title="Opportunities by Experience Level",
            text="Count"
        )
        st.plotly_chart(fig4, width="stretch")
           # Deadline status chart
    st.subheader("Opportunities by Deadline Status")

    deadline_counts = (
        filtered_df["deadline_status"]
        .value_counts()
        .reset_index()
    )

    deadline_counts.columns = ["Deadline Status", "Opportunities"]

    fig_deadline = px.bar(
        deadline_counts,
        x="Deadline Status",
        y="Opportunities",
        title="Application Deadline Analysis",
        text="Opportunities"
    )

    fig_deadline.update_traces(textposition="outside")

    st.plotly_chart(fig_deadline, width="stretch")

   

    # Remote work analysis
    st.subheader("Work Arrangement")

    remote_counts = (
        filtered_df["remote_type"]
        .value_counts()
        .reset_index()
    )
    remote_counts.columns = ["Work Arrangement", "Opportunities"]

    fig5 = px.bar(
        remote_counts,
        x="Work Arrangement",
        y="Opportunities",
        title="Opportunities by Work Arrangement",
        text="Opportunities"
    )
    st.plotly_chart(fig5, width="stretch")

    # Job listings table
    st.subheader("Opportunity Listings")

    display_columns = [
        "title",
        "organization",
        "location",
        "contract_type",
        "experience_level",
        "remote_type",
        "deadline",
         "deadline_status",
        "apply_url"
    ]

    available_columns = [
        column for column in display_columns
        if column in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[available_columns],
        width="stretch",
        hide_index=True
    )

    # Download filtered data
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Opportunities as CSV",
        data=csv,
        file_name="nepal_job_opportunities.csv",
        mime="text/csv"
    )