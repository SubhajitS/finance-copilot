-- Migration script to create transaction_raw table
CREATE TABLE IF NOT EXISTS transaction_raw (
    id SERIAL PRIMARY KEY,
    date TEXT NOT NULL,
    description TEXT NULL,
    chq_ref_no TEXT NULL,
    value_dt TEXT NULL,
    withdrawl_amt TEXT NULL,
    deposit_amt TEXT NULL,
    closing_balance TEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
