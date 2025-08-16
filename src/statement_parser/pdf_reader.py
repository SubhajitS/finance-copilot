import pdfplumber
import os
from io import StringIO
from repository.transaction_repo import bulk_insert_transaction_raw

STATEMENT_DIR = os.path.join(os.path.dirname(__file__), '../../statement')

def read_pdf_text(filename, password=None):
    pdf_path = os.path.join(STATEMENT_DIR, filename)
    with pdfplumber.open(pdf_path, password=password) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        for page in pdf.pages:
            read_pdf_table(page)
    return text

def read_pdf_table(page):
    tables = page.extract_tables()
    print("\n🔹 Tables Found:")
    for table in tables:
        if is_valid_table_header(table[0]):
            dump_raw_transactions_to_db(table[1:])

def is_valid_table_header(header_row):
    expected_headers = [
    "Date", "Narration", "Chq./Ref.No.", "ValueDt",
    "WithdrawalAmt.", "DepositAmt.", "ClosingBalance"
    ]
    return header_row == expected_headers

def dump_raw_transactions_to_db(transactions):
    # Filter out empty transactions
    filtered = [t for t in transactions if t != ['', None, None, None, None, None, None] and t[-1] is not None]
    if not filtered:
        print("No valid transactions to insert.")
        return

    # Prepare CSV data for COPY
    csv_buffer = StringIO()
    for row in filtered:
        # Replace None with empty string and escape commas
        csv_row = [str(col or '').replace('\n', ' ').replace(', ', ' ').replace(',', '') for col in row]
        csv_buffer.write(",".join(csv_row) + "\n")
    csv_buffer.seek(0)

    bulk_insert_transaction_raw(csv_buffer)
    print(f"Inserted {len(filtered)} transactions.")
