import pdfplumber
import os

STATEMENT_DIR = os.path.join(os.path.dirname(__file__), '../../statement')

def read_pdf_text(filename):
    """
    Reads text from a PDF file in the statement directory using pdfplumber.
    Returns the extracted text as a string.
    """
    pdf_path = os.path.join(STATEMENT_DIR, filename)
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    return text