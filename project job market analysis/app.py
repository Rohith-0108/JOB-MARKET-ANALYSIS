import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Job Market Dashboard",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.title("Job Market Analytics Dashboard")

st.write("Developed by TechTeens | BE CSE")
# -----------------------------
# LOAD DATA
# -----------------------------
jobs_df = pd.read_csv("jobs_with_skills.csv")
skills_df = pd.read_csv("skill_frequency.csv")

# Rename columns
skills_df.columns = ["Skill", "Count"]

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("Dashboard Filters")

selected_company = st.sidebar.selectbox(
    "Select Company",
    ["All"] + list(jobs_df["company"].dropna().unique())
)

# -----------------------------
# FILTER DATA
# -----------------------------
if selected_company != "All":
    filtered_df = jobs_df[jobs_df["company"] == selected_company]
else:
    filtered_df = jobs_df

# -----------------------------
# KPI METRICS
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(filtered_df))

col2.metric("Total Companies", filtered_df["company"].nunique())

col3.metric("Total Locations", filtered_df["location"].nunique())

# -----------------------------
# DATASET PREVIEW
# -----------------------------
st.subheader("Dataset Preview")

# Search box
search_job = st.text_input("Search Job Title")

if search_job:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search_job, case=False, na=False)
    ]

st.dataframe(filtered_df.head())

# -----------------------------
# TOP SKILLS CHART
# -----------------------------
st.subheader("Top Demanded Skills")

top_skills = skills_df.head(10)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(top_skills["Skill"], top_skills["Count"])

plt.xticks(rotation=45)

plt.xlabel("Skills")
plt.ylabel("Count")
plt.title("Top Skills")

st.pyplot(fig)

# -----------------------------
# TOP COMPANIES CHART
# -----------------------------
st.subheader("Top Hiring Companies")

company_counts = filtered_df["company"].value_counts().head(10)

fig2, ax2 = plt.subplots(figsize=(10,5))

company_counts.plot(kind="bar", ax=ax2)

plt.xticks(rotation=45)

plt.xlabel("Company")
plt.ylabel("Jobs")
plt.title("Top Companies")

st.pyplot(fig2)

# -----------------------------
# TOP LOCATIONS CHART
# -----------------------------
st.subheader("Top Hiring Locations")

location_counts = filtered_df["location"].value_counts().head(10)

fig3, ax3 = plt.subplots(figsize=(10,5))

location_counts.plot(kind="bar", ax=ax3)

plt.xticks(rotation=45)

plt.xlabel("Location")
plt.ylabel("Jobs")
plt.title("Top Locations")

st.pyplot(fig3)

# -----------------------------
# INSIGHTS SECTION
# -----------------------------
st.subheader("Project Insights")

st.write("""
- SQL and Python are among the most demanded skills.
- Major hiring is concentrated in tech cities.
- Top companies frequently hire for analytics roles.
- The dashboard helps students understand current job market trends.
""")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.write("Developed using Python, Pandas, Matplotlib and Streamlit")