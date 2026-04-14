"""
Project: Online Shop Data Pipeline & Analytics Dashboard
Author: Amin Ahmed (GitHub: aminah7med)
Description:
This project implements an end-to-end data pipeline for an e-commerce system,
including data ingestion (CSV → MySQL), database design, analytics queries,
and an interactive dashboard using Streamlit.

Technologies:
- Python
- MySQL
- Pandas
- Streamlit
- Plotly
"""
import mysql.connector
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent.parent / ".env")
# load environment variables
load_dotenv()
MYSQL_HOST = os.getenv("DB_HOST")
MYSQL_PORT = os.getenv("DB_PORT")
MYSQL_USER = os.getenv("DB_USER")
MYSQL_PASS = os.getenv("DB_PASSWORD")
MYSQL_DB = os.getenv("DB_NAME")

DATA_DIR = Path("data")

TABLES = [
    "customers",
    "suppliers",
    "products",
    "orders",
    "order_items",
    "reviews",
    "payment",
    "shipments"
]

def connect():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        port=int(MYSQL_PORT),
        user=MYSQL_USER,
        password=MYSQL_PASS,
        database=MYSQL_DB
    )

def load_table(cur, table_name):

    path = DATA_DIR / f"{table_name}.csv"

    df = pd.read_csv(path)

    cols = ",".join(df.columns)

    vals = ",".join(["%s"] * len(df.columns))

    sql = f"INSERT INTO {table_name} ({cols}) VALUES ({vals})"

    cur.executemany(sql, df.values.tolist())


def main():

    conn = connect()

    cur = conn.cursor()

    for tname in TABLES:

        print(f"Loading {tname}...")

        load_table(cur, tname)

        conn.commit()

        print("Done")

    conn.close()


if __name__ == "__main__":
    main()
    
    
print(MYSQL_HOST, MYSQL_PORT)