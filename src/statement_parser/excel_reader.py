from io import StringIO
import pandas as pd
import os

from repository.transaction_repo import bulk_insert_transaction_raw

STATEMENT_DIR = os.path.join(os.path.dirname(__file__), '../../statement')

def read_excel_text(filename):
    excel_path = os.path.join(STATEMENT_DIR, filename)
    df_raw = pd.read_excel(excel_path, engine='xlrd')
    expected_headers = ['Date', 'Narration', 'Chq./Ref.No.', 'Value Dt', 'Withdrawal Amt.', 'Deposit Amt.', 'Closing Balance']
    number_cols = ["Withdrawal Amt.", "Deposit Amt."]
    header_row_idx = df_raw.index[df_raw.apply(lambda r: list(r)[:len(expected_headers)] == expected_headers, axis=1)][0]
    footer_row_idx = df_raw.index[df_raw.apply(lambda r: r.astype(str).str.contains(r"\*{10,}").any(), axis=1)][-1]
    df = pd.read_excel(excel_path, skiprows=header_row_idx+1, nrows=footer_row_idx-header_row_idx-3, engine='xlrd').fillna('')
    transactions_inserted = dump_raw_transactions_to_db([tx for tx in df.values.tolist() if any(tx) and not tx[0].startswith('*')])
    return transactions_inserted

def dump_raw_transactions_to_db(transactions):
    if not transactions and not any(transactions):
        return 0
    csv_buffer = StringIO()
    for row in transactions:
        # Replace None with empty string and escape commas
        csv_row = [str(col or '').replace('\n', ' ').replace(', ', ' ').replace(',', '') for col in row]
        csv_buffer.write(",".join(csv_row) + "\n")
    csv_buffer.seek(0)
    bulk_insert_transaction_raw(csv_buffer)
    return len(transactions)
