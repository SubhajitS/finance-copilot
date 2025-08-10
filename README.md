# Finance Copilot

A Python project for reading and parsing PDF statements using [`pdfplumber`](https://github.com/jsvine/pdfplumber).

## Project Structure

```
finance-copilot/
├── src/                      # Source code
│   └── statement_parser/
│       └── pdf_reader.py
├── test/                     # Unit tests
│   └── test_pdf_reader.py
├── statement/                # PDF statements (ignored except for empty.pdf)
│   └── empty.pdf
├── .gitignore                # Git ignore rules
├── README.md                 # Project documentation
```

## Features

- Reads PDF files from the `statement/` folder using `pdfplumber`
- Isolated source and test code
- Unit tests with `pytest`
- Ignores generated files, virtual environments, and most PDFs in version control

## Setup

1. **Install dependencies:**
   ```sh
   pip install pdfplumber pytest
   ```

2. **Run tests:**
   ```sh
   pytest
   ```

## .gitignore Highlights

- Ignores Python cache, virtual environments, test/coverage reports, and build artifacts
- Ignores all PDFs in `statement/` except `empty.pdf` (used for testing)
- Ignores VS Code settings and MacOS system files

## Usage

Import and use the PDF reader in your code:
```python
from statement_parser.pdf_reader import read_pdf_text

text = read_pdf_text('empty.pdf')