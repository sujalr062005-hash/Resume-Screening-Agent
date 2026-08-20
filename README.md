# Resume Screening Agent

An AI-assisted resume screening system that compares multiple
candidate resumes against a Job Description, calculates relevance
scores, ranks candidates, and generates explanations.

## Features

- Supports TXT, PDF and DOCX resumes
- Processes 10+ resumes in one run
- Extracts skills, experience and education
- Calculates skill-match score
- Calculates experience score
- Calculates education score
- Uses TF-IDF and cosine similarity for NLP relevance
- Calculates a weighted final score
- Ranks candidates automatically
- Generates reasoning for each candidate
- Exports ranked results to CSV and JSON

---

## How It Works

```text
Job Description
       |
       v
Resume Parser
       |
       v
Extract Resume Text
       |
       +----------------+
       |                |
       v                v
Skills             Experience
       |                |
       +-------+--------+
               |
               v
           Education
               |
               v
       NLP Similarity
               |
               v
        Weighted Score
               |
               v
           Ranking
               |
        +------+------+
        |             |
        v             v
       CSV           JSON