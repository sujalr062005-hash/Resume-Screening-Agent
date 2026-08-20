import os
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.parser import read_resume
from src.reasoning import generate_reason


# ==========================================
# 1. SETTINGS
# ==========================================

resume_folder = "data/resumes"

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

required_experience = 2


# ==========================================
# 2. READ JOB DESCRIPTION
# ==========================================

with open(
    "data/job_description.txt",
    "r",
    encoding="utf-8"
) as file:

    job_description = file.read()


# ==========================================
# 3. FIND TXT, PDF AND DOCX RESUMES
# ==========================================

files = os.listdir(resume_folder)

resume_files = []

for file in files:

    if file.lower().endswith(
        (".txt", ".pdf", ".docx")
    ):

        resume_files.append(file)


print("==========================================")
print("       RESUME SCREENING AGENT")
print("==========================================")

print("\nResumes found:", len(resume_files))


# ==========================================
# 4. PROCESS EACH RESUME
# ==========================================

results = []


for file in resume_files:

    file_path = os.path.join(
        resume_folder,
        file
    )

    print("\nProcessing:", file)

    # --------------------------------------
    # Read resume using our parser
    # --------------------------------------

    try:

        resume = read_resume(file_path)

    except Exception as error:

        print("Error reading:", file)
        print(error)

        continue


    # ======================================
    # SKILL SCORE
    # ======================================

    matched_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in resume.lower():

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)


    skill_score = (
        len(matched_skills)
        / len(required_skills)
    ) * 100


    # ======================================
    # EXPERIENCE SCORE
    # ======================================

    experience_match = re.search(
        r"Experience:\s*(\d+(?:\.\d+)?)\s*years",
        resume,
        re.IGNORECASE
    )

    if experience_match:

        candidate_experience = float(
            experience_match.group(1)
        )

    else:

        candidate_experience = 0


    if candidate_experience >= required_experience:

        experience_score = 100

    else:

        experience_score = (
            candidate_experience
            / required_experience
        ) * 100


    # ======================================
    # EDUCATION SCORE
    # ======================================

    education_match = re.search(
        r"Education:\s*(.*?)(?=\n\s*Experience:)",
        resume,
        re.IGNORECASE | re.DOTALL
    )

    if education_match:

        education = education_match.group(1).strip()

    else:

        education = ""


    if "bachelor" in education.lower():

        education_score = 100

    else:

        education_score = 0


    # ======================================
    # NLP SIMILARITY
    # ======================================

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    vectors = vectorizer.fit_transform([
        job_description,
        resume
    ])

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0]

    nlp_score = similarity * 100


    # ======================================
    # FINAL SCORE
    # ======================================

    final_score = (
        skill_score * 0.40
        + experience_score * 0.25
        + education_score * 0.20
        + nlp_score * 0.15
    )


    # ======================================
    # SAVE RESULT
    # ======================================

    candidate_result = {

    "file": file,

    "skill_score": skill_score,

    "experience_score": experience_score,

    "education_score": education_score,

    "nlp_score": nlp_score,

    "final_score": final_score,

    "matched_skills": matched_skills,

    "missing_skills": missing_skills
}


candidate_result["reasoning"] = generate_reason(
    candidate_result
)


results.append(candidate_result)

# ==========================================
# 5. SORT CANDIDATES
# ==========================================

results.sort(
    key=lambda x: x["final_score"],
    reverse=True
)


# ==========================================
# 6. DISPLAY FINAL RANKING
# ==========================================

print("\n==========================================")
print("             FINAL RANKING")
print("==========================================")


for rank, candidate in enumerate(
    results,
    start=1
):

    print(
        f"\nRank {rank}: {candidate['file']}"
    )

    print(
        f"Final Score: "
        f"{candidate['final_score']:.2f}%"
    )

    print(
        f"Skill Score: "
        f"{candidate['skill_score']:.2f}%"
    )

    print(
        f"Experience Score: "
        f"{candidate['experience_score']:.2f}%"
    )

    print(
        f"Education Score: "
        f"{candidate['education_score']:.2f}%"
    )

    print(
        f"NLP Score: "
        f"{candidate['nlp_score']:.2f}%"
    )

    print(
        "Matched Skills:",
        ", ".join(candidate["matched_skills"])
    )

    print(
        "Missing Skills:",
        ", ".join(candidate["missing_skills"])
    )
    import csv
import json
print(
    "Reasoning:",
    candidate["reasoning"]
)

# ==========================================
# 7. SAVE RANKING TO CSV
# ==========================================

os.makedirs("output", exist_ok=True)


csv_file = "output/ranked_candidates.csv"


with open(
    csv_file,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    # Header
    writer.writerow([
    "Rank",
    "Candidate",
    "Final Score",
    "Skill Score",
    "Experience Score",
    "Education Score",
    "NLP Score",
    "Matched Skills",
    "Missing Skills",
    "Reasoning"
])

    # Candidate data
    for rank, candidate in enumerate(
        results,
        start=1
    ):

     writer.writerow([
    rank,
    candidate["file"],
    round(candidate["final_score"], 2),
    round(candidate["skill_score"], 2),
    round(candidate["experience_score"], 2),
    round(candidate["education_score"], 2),
    round(candidate["nlp_score"], 2),
    ", ".join(candidate["matched_skills"]),
    ", ".join(candidate["missing_skills"]),
    candidate["reasoning"]
])


# ==========================================
# 8. SAVE RANKING TO JSON
# ==========================================

json_file = "output/ranked_candidates.json"


json_results = []


for rank, candidate in enumerate(
    results,
    start=1
):

    json_results.append({

        "rank": rank,

        "candidate": candidate["file"],

        "final_score": round(
            candidate["final_score"],
            2
        ),

        "skill_score": round(
            candidate["skill_score"],
            2
        ),

        "experience_score": round(
            candidate["experience_score"],
            2
        ),

        "education_score": round(
            candidate["education_score"],
            2
        ),

        "nlp_score": round(
            candidate["nlp_score"],
            2
        ),

        "matched_skills":
            candidate["matched_skills"],

        "missing_skills":
            candidate["missing_skills"],

        "reasoning":
        candidate["reasoning"]
    })


with open(
    json_file,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        json_results,
        file,
        indent=4
    )


print("\n==========================================")
print("       OUTPUT FILES CREATED")
print("==========================================")

print("CSV :", csv_file)
print("JSON:", json_file)