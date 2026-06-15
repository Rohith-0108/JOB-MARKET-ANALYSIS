import pandas as pd

# Load dataset
df = pd.read_csv("jobs_with_skills.csv")

# Convert skills into separate rows
skills_series = df["Skills"].dropna().str.split(",")

# Flatten all skills
all_skills = []

for skills in skills_series:
    for skill in skills:
        all_skills.append(skill.strip())

# Count frequency
skill_counts = pd.Series(all_skills).value_counts()

# Print top skills
print(skill_counts)

# Save results
skill_counts.to_csv("skill_frequency.csv")

print("Skill frequency analysis completed!")