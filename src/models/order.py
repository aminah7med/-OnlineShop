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
from datetime import datetime

@dataclass
class Order:
    order_id:    int
    order_date:  datetime
    customer_id: int
    total_price: Decimal