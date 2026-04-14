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
from decimal import Decimal

@dataclass
class Payment:
    payment_id:         int
    order_id:           int
    payment_method:     str
    amount:             Decimal
    transaction_status: str