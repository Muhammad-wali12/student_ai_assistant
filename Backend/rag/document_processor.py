
import fitz
from docx import Document
from pathlib import Path


def extract_pdf_text(file_path):
    text = ""

    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text() + "\n"

    return text


def extract_docx_text(file_path):
    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_text(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    elif extension == ".docx":
        return extract_docx_text(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")
