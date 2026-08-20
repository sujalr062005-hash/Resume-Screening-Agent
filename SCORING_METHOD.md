# Resume Screening Scoring Method

## Overview

The Resume Screening Agent ranks candidates by comparing each
resume against the provided Job Description.

Each candidate receives four scores:

1. Skill Match Score
2. Experience Score
3. Education Score
4. NLP Similarity Score

These scores are combined into a final weighted score.

---

## 1. Skill Match Score - 40%

The system maintains a list of required skills from the Job Description.

For each candidate, the system checks whether each required skill
appears in the resume.

Formula:

Skill Score = (Matched Skills / Total Required Skills) × 100

Example:

If a candidate matches 7 out of 9 required skills:

Skill Score = (7 / 9) × 100 = 77.78%

---

## 2. Experience Score - 25%

The system extracts the candidate's years of experience.

The minimum required experience is currently 2 years.

If the candidate meets or exceeds the requirement:

Experience Score = 100%

Otherwise:

Experience Score =
(Candidate Experience / Required Experience) × 100

---

## 3. Education Score - 20%

The system checks whether the candidate has a bachelor's degree.

If a bachelor's degree is detected:

Education Score = 100%

Otherwise:

Education Score = 0%

---

## 4. NLP Similarity Score - 15%

TF-IDF is used to convert the Job Description and resume text
into numerical vectors.

Cosine similarity is then calculated between the two vectors.

The similarity value is converted into a percentage.

A higher similarity indicates that the resume contains more
language related to the Job Description.

---

## 5. Final Score

The final score is calculated using the following weights:

Skill Match       = 40%
Experience        = 25%
Education         = 20%
NLP Similarity    = 15%

Formula:

Final Score =
(Skill × 0.40)
+ (Experience × 0.25)
+ (Education × 0.20)
+ (NLP × 0.15)

---

## Why These Weights?

Skills receive the highest weight because technical skill
alignment is the most important factor for the target role.

Experience and education receive moderate weights.

NLP similarity is used as an additional signal to determine
how closely the overall resume content relates to the Job
Description.

---

## Limitations

The current system uses rule-based extraction for skills,
experience and education.

TF-IDF measures lexical similarity and does not fully understand
semantic meaning.

For example, two sentences with similar meaning but very
different words may receive a lower similarity score.

A future version could use an LLM or sentence-transformer
embeddings for stronger semantic understanding.