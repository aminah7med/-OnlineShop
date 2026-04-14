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
from src.models.payment import Payment


class PaymentRepo(BaseRepo):

    def get_all(self):
        self.cursor.execute("SELECT * FROM payment")
        rows = self.cursor.fetchall()
        return [Payment(*row) for row in rows]