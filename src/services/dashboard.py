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
import sys
import os

# حل مشكلة src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import streamlit as st
import pandas as pd
import plotly.express as px
from src.db.base_repo import BaseRepo

st.set_page_config(page_title="Pro Shop Dashboard", layout="wide")

# CSS Fix
st.markdown("""
    <style>
    [data-testid="stMetricValue"] { font-size: 25px; color: #007bff; }
    </style>
""", unsafe_allow_html=True)

st.title("🚀 Advanced E-Commerce Analytics")

repo = BaseRepo()

# ======================
# 🛠️ Sidebar Filters
# ======================
st.sidebar.header("Filter Options")

date_range = st.sidebar.date_input("Select Date Range", [])

# ======================
# 🧠 Date Filter Logic
# ======================
date_filter = ""

if len(date_range) == 2:
    start_date, end_date = date_range
    date_filter = f"WHERE order_date BETWEEN '{start_date}' AND '{end_date}'"

# ======================
# 💰 Metrics
# ======================
repo.cursor.execute(f"""
    SELECT 
        IFNULL(SUM(total_price),0),
        COUNT(*),
        IFNULL(AVG(total_price),0)
    FROM orders
    {date_filter}
""")

stats = repo.cursor.fetchone()

# Active Customers حقيقي
repo.cursor.execute(f"""
    SELECT COUNT(DISTINCT customer_id)
    FROM orders
    {date_filter}
""")

active_customers = repo.cursor.fetchone()[0]

m1, m2, m3, m4 = st.columns(4)

m1.metric("💰 Total Revenue", f"${stats[0]:,.2f}")
m2.metric("📦 Total Orders", stats[1])
m3.metric("📈 Avg Order Value", f"${stats[2]:,.2f}")
m4.metric("👥 Active Customers", active_customers)

st.divider()

# ======================
# 👤 Top Customers
# ======================
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("👤 Top Customers")

    repo.cursor.execute(f"""
        SELECT 
            CONCAT(c.first_name, ' ', c.last_name) AS name,
            SUM(o.total_price) AS total_spent
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        {date_filter}
        GROUP BY c.customer_id
        ORDER BY total_spent DESC
        LIMIT 5
    """)

    data = repo.cursor.fetchall()

    if data:
        df = pd.DataFrame(data, columns=["Name", "Total Spent"])
        fig = px.bar(df, x="Name", y="Total Spent",
                     color="Total Spent", template="seaborn")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available")

# ======================
# 📦 Products
# ======================
with col_right:
    st.subheader("📦 Product Distribution")

    repo.cursor.execute(f"""
        SELECT 
            p.product_name,
            SUM(oi.quantity) AS total_sold
        FROM products p
        JOIN order_items oi ON p.product_id = oi.product_id
        GROUP BY p.product_id
        ORDER BY total_sold DESC
        LIMIT 5
    """)

    data = repo.cursor.fetchall()

    if data:
        df = pd.DataFrame(data, columns=["Product", "Units Sold"])
        fig = px.pie(df, names="Product", values="Units Sold", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available")

# ======================
# 📈 Trend
# ======================
st.subheader("📈 Sales Trend")

repo.cursor.execute(f"""
    SELECT 
        DATE(order_date) as date,
        SUM(total_price)
    FROM orders
    {date_filter}
    GROUP BY date
    ORDER BY date
""")

data = repo.cursor.fetchall()

if data:
    df = pd.DataFrame(data, columns=["Date", "Revenue"])
    fig = px.line(df, x="Date", y="Revenue", markers=True)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("No data available")

repo.close()