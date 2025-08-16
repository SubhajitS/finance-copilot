from dotenv import load_dotenv
import os
import psycopg2

def bulk_insert_transaction_raw(csv_buffer):
    load_dotenv()
    db_params = {
                'host': os.getenv('PGHOST', 'localhost'),
                'port': os.getenv('PGPORT', 5432),
                'dbname': os.getenv('PGDATABASE', 'finance'),
                'user': os.getenv('PGUSER', 'postgres'),
                'password': os.getenv('PGPASSWORD', 'postgres'),
            }

    try:
        conn = psycopg2.connect(**db_params)
        cur = conn.cursor()
        # Adjust table/column names as per your schema
        cur.copy_expert(
            sql="""
            COPY transaction_raw (date, description, chq_ref_no, value_dt, withdrawl_amt, deposit_amt, closing_balance)
            FROM STDIN WITH (FORMAT csv)
            """,
            file=csv_buffer
        )
        conn.commit()
    except Exception as e:
        print(f"Error inserting transactions: {e}")
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()