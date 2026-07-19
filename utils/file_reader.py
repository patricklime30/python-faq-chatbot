import pandas as pd
import fitz  # PyMuPDF
from docx import Document

def read_pdf(file):
    """
    Extract text from PDF file
    """

    text = ""

    pdf = fitz.open(
        stream=file.read(),
        filetype="pdf"
    )

    for page in pdf:
        text += page.get_text()

    return text


def read_txt(file):
    """
    Extract text from TXT file
    """

    text = file.read().decode("utf-8")

    return text


def read_csv(file):
    """
    Read CSV FAQ file
    """

    df = pd.read_csv(file)

    return df.to_string()


def read_docx(file):
    """
    Extract text from Word document
    """

    doc = Document(file)

    text = ""

    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_text(file):

    """
    Detect file type and call correct reader
    """

    extension = file.name.split(".")[-1].lower()

    if extension == "pdf":

        return read_pdf(file)

    elif extension == "txt":

        return read_txt(file)

    elif extension == "csv":

        return read_csv(file)

    elif extension == "docx":

        return read_docx(file)

    else:

        return "Unsupported file type"
