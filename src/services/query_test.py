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

repo = BaseRepo()

repo.cursor.execute("""
    SELECT 
        o.order_id,
        c.first_name,
        c.last_name,
        o.total_price
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    LIMIT 5
""")

rows = repo.cursor.fetchall()

for row in rows:
    print(row)

repo.close()