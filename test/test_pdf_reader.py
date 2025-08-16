import pytest
from statement_parser.pdf_reader import read_pdf_text, STATEMENT_DIR
import os
from dotenv import load_dotenv

def test_read_pdf_text_empty():
    # Test reading the empty PDF
    text = read_pdf_text('empty.pdf')
    assert text.strip() == ""

def test_read_pdf_text_nonexistent():
    with pytest.raises(FileNotFoundError):
        read_pdf_text('nonexistent.pdf')


def test_read_pdf_text_secured():
    load_dotenv()
    password = os.getenv('PDF_PASSWORD')
    assert password, "PDF_PASSWORD environment variable must be set"
    text = read_pdf_text('secured.pdf', password=password)
    assert text.strip() != ""
