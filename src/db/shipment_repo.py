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
from src.models.shipment import Shipment


class ShipmentRepo(BaseRepo):

    def get_all(self):
        self.cursor.execute("SELECT * FROM shipments")
        rows = self.cursor.fetchall()
        return [Shipment(*row) for row in rows]