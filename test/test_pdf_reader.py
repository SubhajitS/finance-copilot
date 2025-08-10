import pytest
from statement_parser.pdf_reader import read_pdf_text, STATEMENT_DIR

def test_read_pdf_text_empty():
    # Test reading the empty PDF
    text = read_pdf_text('empty.pdf')
    assert text.strip() == ""

def test_read_pdf_text_nonexistent():
    with pytest.raises(FileNotFoundError):
        read_pdf_text('nonexistent.pdf')
