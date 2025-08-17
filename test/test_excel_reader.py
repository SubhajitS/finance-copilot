import pytest
import os
from statement_parser.excel_reader import read_excel_text, STATEMENT_DIR

def test_read_excel_commit_transactions():
    transaction_committed = read_excel_text("Acct_Statement_XXXXXXXXXXXX_17082025.xls")
    assert transaction_committed > 0, "Expected some transactions to be committed"
    
