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
from src.models.order_item import OrderItem

class OrderItemRepo(BaseRepo):

    def get_by_order(self, order_id: int):
        self.cursor.execute(
            "SELECT * FROM order_items WHERE order_id = %s",
            (order_id,)
        )
        rows = self.cursor.fetchall()
        return [OrderItem(*row) for row in rows]