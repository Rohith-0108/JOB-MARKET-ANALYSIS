import pandas as pd

# Load your dataset
df = pd.read_csv("clean_jobs.csv")

# Skills to search
skills_list = [
    "Python",
    "SQL",
    "Excel",
    "Power BI",
    "Tableau",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Statistics",
    "Data Analysis"
]

# Function to find skills
def extract_skills(description):

    found_skills = []

    for skill in skills_list:

        if skill.lower() in str(description).lower():
            found_skills.append(skill)

    return ", ".join(found_skills)

# Create new Skills column
df["Skills"] = df["description"].apply(extract_skills)

# Save updated CSV
df.to_csv("jobs_with_skills.csv", index=False)

print("Skills column created successfully!")