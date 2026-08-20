import pymupdf
from docx import Document


def read_txt(file_path):
    """Read a TXT resume."""
    
    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:
        
        return file.read()


def read_pdf(file_path):
    """Read a PDF resume."""
    
    document = pymupdf.open(file_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


def read_docx(file_path):
    """Read a DOCX resume."""
    
    document = Document(file_path)

    text = []

    for paragraph in document.paragraphs:
        text.append(paragraph.text)

    return "\n".join(text)


def read_resume(file_path):
    """Read TXT, PDF or DOCX resume."""

    if file_path.lower().endswith(".txt"):
        return read_txt(file_path)

    elif file_path.lower().endswith(".pdf"):
        return read_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return read_docx(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {file_path}"
        )