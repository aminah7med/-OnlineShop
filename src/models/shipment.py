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
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Shipment:
    shipment_id:     int
    order_id:        int
    shipment_date:   datetime
    carrier:         str
    tracking_number: str
    delivery_date:   datetime
    shipment_status: str