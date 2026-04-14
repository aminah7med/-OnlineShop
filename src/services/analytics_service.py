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
from src.db.base_repo import BaseRepo


def top_customers(limit=5):
    repo = BaseRepo()

    repo.cursor.execute(f"""
        SELECT 
            c.customer_id,
            c.first_name,
            c.last_name,
            SUM(o.total_price) AS total_spent
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_id
        ORDER BY total_spent DESC
        LIMIT {limit}
    """)

    results = repo.cursor.fetchall()
    repo.close()
    return results


if __name__ == "__main__":
    data = top_customers()

    for row in data:
        print(row)