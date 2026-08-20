import os


resume_folder = "data/resumes"

os.makedirs(resume_folder, exist_ok=True)


resumes = {

    "candidate3.txt": """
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
""",

    "candidate4.txt": """
Name: Arjun Mehta

Education:
Bachelor of Engineering in Computer Science

Experience:
3 years

Skills:
Python, SQL, Machine Learning, Pandas, Git, REST API, Docker

Experience Summary:
Worked as a software engineer.
Developed Python applications and machine learning models.
Built REST APIs and containerized applications using Docker.
""",

    "candidate5.txt": """
Name: Sneha Rao

Education:
Bachelor of Engineering in Electronics and Communication Engineering

Experience:
2 years

Skills:
Python, SQL, Git, REST API, Docker

Experience Summary:
Worked as a Python developer.
Developed REST APIs and worked with SQL databases.
Used Docker and Git for application development.
""",

    "candidate6.txt": """
Name: Vikram Singh

Education:
Bachelor of Computer Applications

Experience:
1 year

Skills:
Python, SQL, Pandas, Git

Experience Summary:
Worked as a junior Python developer.
Performed data analysis using pandas and worked with SQL.
""",

    "candidate7.txt": """
Name: Neha Kapoor

Education:
Bachelor of Engineering in Computer Science

Experience:
5 years

Skills:
Java, C++, SQL, Git, Docker

Experience Summary:
Worked as a senior software engineer.
Developed enterprise applications using Java and C++.
Worked with SQL databases and Docker.
""",

    "candidate8.txt": """
Name: Rohan Das

Education:
Bachelor of Technology in Computer Science

Experience:
3 years

Skills:
Python, Machine Learning, Pandas, Scikit-learn, SQL, Git

Experience Summary:
Worked on machine learning projects.
Built predictive models using Python and scikit-learn.
Performed data analysis using pandas.
""",

    "candidate9.txt": """
Name: Kavya Menon

Education:
Bachelor of Technology in Information Technology

Experience:
2 years

Skills:
Python, SQL, REST API, Git, AWS, Docker

Experience Summary:
Worked as a backend developer.
Developed Python REST APIs.
Worked with SQL databases and deployed services on AWS.
Used Docker for deployment.
""",

    "candidate10.txt": """
Name: Aditya Verma

Education:
Bachelor of Engineering in Mechanical Engineering

Experience:
4 years

Skills:
Python, Git

Experience Summary:
Worked in automation engineering.
Used Python for scripting and automation tasks.
""",

    "candidate11.txt": """
Name: Divya Shah

Education:
Bachelor of Engineering in Computer Science

Experience:
6 years

Skills:
Python, SQL, Machine Learning, Pandas, Scikit-learn,
REST API, Git, AWS, Docker

Experience Summary:
Worked as a machine learning engineer.
Developed machine learning systems using Python.
Built data pipelines, REST APIs and deployed services
using AWS and Docker.
""",

    "candidate12.txt": """
Name: Karan Joshi

Education:
Bachelor of Engineering in Electronics Engineering

Experience:
2 years

Skills:
Python, Machine Learning, Git, AWS

Experience Summary:
Worked on machine learning applications using Python.
Used AWS for deployment and Git for version control.
"""
}


for filename, content in resumes.items():

    file_path = os.path.join(
        resume_folder,
        filename
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(content.strip())


print("Sample resumes created successfully!")

print(
    "Total resumes created:",
    len(resumes)
)