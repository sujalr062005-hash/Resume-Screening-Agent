import os

from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


resume_folder = "data/resumes"


# ==========================================
# Helper: create DOCX
# ==========================================

def create_docx(filename, text):

    file_path = os.path.join(
        resume_folder,
        filename
    )

    document = Document()

    for line in text.splitlines():

        document.add_paragraph(line)

    document.save(file_path)


# ==========================================
# Helper: create PDF
# ==========================================

def create_pdf(filename, text):

    file_path = os.path.join(
        resume_folder,
        filename
    )

    document = SimpleDocTemplate(
        file_path
    )

    styles = getSampleStyleSheet()

    paragraphs = []

    for line in text.splitlines():

        if line.strip():

            paragraphs.append(
                Paragraph(
                    line,
                    styles["Normal"]
                )
            )

    document.build(paragraphs)


# ==========================================
# Candidate 2 → DOCX
# ==========================================

candidate2 = """
Name: Rahul Kumar

Education:
Bachelor of Engineering in Electronics and Communication Engineering

Experience:
2 years

Skills:
Python, SQL, Git, REST API

Experience Summary:
Worked as a Python developer.
Developed REST APIs and worked with SQL databases.
Used Git for software development.
"""


# ==========================================
# Candidate 3 → PDF
# ==========================================

candidate3 = """
Name: Priya Nair

Education:
Bachelor of Technology in Information Technology

Experience:
4 years

Skills:
Python, SQL, Machine Learning, Pandas, Scikit-learn, Git, REST API, AWS

Experience Summary:
Worked as a machine learning engineer.
Developed predictive models using Python and scikit-learn.
Built REST APIs and worked with SQL databases.
Deployed applications using AWS.
"""


# ==========================================
# Create the files
# ==========================================

create_docx(
    "candidate2.docx",
    candidate2
)

create_pdf(
    "candidate3.pdf",
    candidate3
)


print("Mixed-format resumes created successfully!")

print("Created:")
print("- candidate2.docx")
print("- candidate3.pdf")