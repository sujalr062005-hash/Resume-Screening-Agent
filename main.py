# Read the Job Description

with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()


# Read the Resume

with open("data/resumes/candidate1.txt", "r", encoding="utf-8") as file:
    resume = file.read()


# Skills required by the company

required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Pandas",
    "Scikit-learn",
    "REST API",
    "Git",
    "AWS",
    "Docker"
]


# Check which skills the candidate has

matched_skills = []
missing_skills = []

for skill in required_skills:

    if skill.lower() in resume.lower():
        matched_skills.append(skill)
    else:
        missing_skills.append(skill)


# Display results

print("========== RESUME SCREENING ==========")

print("\nMatched Skills:")
for skill in matched_skills:
    print("✓", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("✗", skill)
skill_score = (
    len(matched_skills) / len(required_skills)
) * 100

print("\nSkill Score:", round(skill_score, 2), "%")
# Required experience from the Job Description
required_experience = 2

# Candidate's experience
candidate_experience = 3

# Calculate experience score
if candidate_experience >= required_experience:
    experience_score = 100
else:
    experience_score = (
        candidate_experience / required_experience
    ) * 100

print("\nExperience Score:", round(experience_score, 2), "%")
# Education requirement
required_education = "bachelor"

# Candidate's education
candidate_education = "Bachelor of Engineering in Computer Science"

# Check education
if required_education.lower() in candidate_education.lower():
    education_score = 100
else:
    education_score = 0

print("\nEducation Score:", education_score, "%")
# NLP similarity score
nlp_score = 51.90


# Calculate final candidate score
final_score = (
    skill_score * 0.40
    + experience_score * 0.25
    + education_score * 0.20
    + nlp_score * 0.15
)


print("\n================================")
print("       FINAL CANDIDATE SCORE")
print("================================")

print("Skill Score:      ", round(skill_score, 2), "%")
print("Experience Score: ", round(experience_score, 2), "%")
print("Education Score:  ", round(education_score, 2), "%")
print("NLP Score:        ", round(nlp_score, 2), "%")

print("--------------------------------")

print(
    "FINAL SCORE:      ",
    round(final_score, 2),
    "%"
)