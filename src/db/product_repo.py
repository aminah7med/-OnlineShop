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
from src.models.product import Product

class ProductRepo(BaseRepo):

    def get_all(self):
        self.cursor.execute("SELECT * FROM products")
        rows = self.cursor.fetchall()
        return [Product(*row) for row in rows]

    def get_by_id(self, product_id: int):
        self.cursor.execute(
            "SELECT * FROM products WHERE product_id = %s",
            (product_id,)
        )
        row = self.cursor.fetchone()
        return Product(*row) if row else None