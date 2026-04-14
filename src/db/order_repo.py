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
from src.models.order import Order

class OrderRepo(BaseRepo):

    def get_all(self):
        self.cursor.execute("SELECT * FROM orders")
        rows = self.cursor.fetchall()
        return [Order(*row) for row in rows]

    def get_by_customer(self, customer_id: int):
        self.cursor.execute(
            "SELECT * FROM orders WHERE customer_id = %s",
            (customer_id,)
        )
        rows = self.cursor.fetchall()
        return [Order(*row) for row in rows]