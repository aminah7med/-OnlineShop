# OnlineShop — End-to-End Data Engineering Pipeline

A production-style data engineering project simulating a real-world e-commerce backend.
Covers the full pipeline from raw CSV ingestion to a live interactive analytics dashboard.

```
CSV Files ──► Python ETL ──► MySQL (Docker) ──► SQL Analytics ──► Streamlit Dashboard
```

---

## Table of Contents

- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Setup & Installation](#setup--installation)
- [Running the Pipeline](#running-the-pipeline)
- [Analytics & Dashboard](#analytics--dashboard)
- [Design Decisions](#design-decisions)
- [Challenges Solved](#challenges-solved)
- [Future Roadmap](#future-roadmap)
- [Author](#author)

---

## Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  CSV Files  │────►│  Python ETL      │────►│  MySQL (Docker) │
│  (8 tables) │     │  Pandas + Repos  │     │  InnoDB Engine  │
└─────────────┘     └──────────────────┘     └────────┬────────┘
                                                       │
                                              ┌────────▼────────┐
                                              │  SQL Analytics  │
                                              │  Layer          │
                                              └────────┬────────┘
                                                       │
                                             ┌─────────▼────────┐
                                             │  Streamlit +     │
                                             │  Plotly Dashboard│
                                             └──────────────────┘
```

**Key design principle:** Each layer has a single responsibility.
The ETL layer does not know about the dashboard. The dashboard does not write SQL directly.

---

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Data Ingestion | Python, Pandas | CSV parsing, cleaning, loading |
| Database | MySQL 8 (InnoDB) | Relational storage with FK constraints |
| Containerization | Docker, docker-compose | Reproducible DB environment |
| Backend Pattern | Repository Pattern | Decoupled data access layer |
| Analytics | SQL (Analytical queries) | Aggregations, KPIs, trends |
| Dashboard | Streamlit + Plotly | Interactive visualizations |
| Configuration | python-dotenv | Environment-based credentials |

---

## Project Structure

```
OnlineShop/
│
├── data/                          # Raw CSV source files
│   ├── customers.csv
│   ├── suppliers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   ├── payment.csv
│   ├── shipments.csv
│   └── reviews.csv
│
├── src/
│   ├── db/                        # Data access layer
│   │   ├── connection.py          # MySQL connection factory
│   │   ├── base_repo.py           # Shared repo base class
│   │   ├── customer_repo.py
│   │   ├── supplier_repo.py
│   │   ├── product_repo.py
│   │   ├── order_repo.py
│   │   ├── order_item_repo.py
│   │   ├── payment_repo.py
│   │   ├── shipment_repo.py
│   │   ├── review_repo.py
│   │   └── load_data.py           # ETL entry point
│   │
│   ├── models/                    # Data models (dataclasses)
│   │   ├── customer.py
│   │   ├── supplier.py
│   │   ├── product.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   ├── payment.py
│   │   ├── shipment.py
│   │   └── review.py
│   │
│   └── services/
│       ├── analytics.py           # SQL analytical queries
│       └── dashboard.py           # Streamlit dashboard
│
├── docker-compose.yml
├── OnlineShop.sql                 # Full DB schema (DDL)
├── .env                           # Environment variables (not committed)
├── requirements.txt
└── README.md
```

---

## Database Schema

8 fully normalized tables with enforced foreign key constraints:

```
customers ◄──── orders ◄──── order_items ────► products ◄──── suppliers
                  │                                │
                  ├──── payment                    └──── reviews
                  └──── shipments                         │
                                          customers ───────┘
```

**Foreign Key Relationships:**

| Child Table | Foreign Key | Parent Table |
|---|---|---|
| products | supplier_id | suppliers |
| orders | customer_id | customers |
| order_items | order_id | orders |
| order_items | product_id | products |
| payment | order_id | orders |
| shipments | order_id | orders |
| reviews | product_id | products |
| reviews | customer_id | customers |

All tables use the **InnoDB** engine to enforce relational integrity.

---

## Setup & Installation

### Prerequisites

- Docker Desktop installed and running
- Python 3.10+
- Git

---

### 1. Clone the Repository

```bash
git clone https://github.com/aminah7med/OnlineShop.git
cd OnlineShop
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=admin
DB_NAME=OnlineShop
```

> ⚠️ Never commit `.env` to version control. It is already listed in `.gitignore`.

### 3. Start MySQL via Docker

```bash
docker-compose up -d
```

This will:
- Pull the `mysql:8` image
- Create the `OnlineShop` database
- Auto-execute `OnlineShop.sql` to build the schema

Verify the container is running:

```bash
docker ps
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Pipeline

### Step 1 — Load Data (ETL)

```bash
python -m src.db.load_data
```

This reads all CSV files from `data/`, cleans the data, and loads it into MySQL
in the correct order to respect foreign key dependencies:

```
customers → suppliers → products → orders → order_items → payment → shipments → reviews
```

### Step 2 — Run the Dashboard

```bash
streamlit run src/services/dashboard.py
```

Then open: [http://localhost:8501](http://localhost:8501)

---

## Analytics & Dashboard

### KPIs Tracked

| Metric | Description |
|---|---|
| Total Revenue | Sum of all completed order values |
| Total Orders | Count of all orders |
| Average Order Value (AOV) | Revenue / Total Orders |
| Active Customers | Customers with at least one order |

### Charts

- **Top 10 Customers by Revenue** — Bar chart
- **Product Sales Distribution** — Pie chart
- **Revenue Trend Over Time** — Line chart
- **Order Status Breakdown** — Bar chart

### Sample Analytical Query

```sql
SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    COUNT(o.order_id)                       AS total_orders,
    SUM(o.total_price)                      AS total_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, customer_name
ORDER BY total_revenue DESC
LIMIT 10;
```

---

## Design Decisions

**Why Repository Pattern?**
Decouples SQL logic from business logic. Swapping the database backend only requires changing the repository layer — nothing else.

**Why Docker for MySQL?**
Guarantees a reproducible, isolated environment. No local MySQL installation required. Schema is auto-applied on first run via `docker-entrypoint-initdb.d`.

**Why python-dotenv?**
Credentials never appear in source code. The same codebase runs in dev, staging, and production by swapping the `.env` file only.

**Why ordered ETL loading?**
InnoDB enforces foreign key constraints at insert time. Loading child tables before their parents causes `ERROR 1452`. The loading sequence is explicitly controlled to prevent this.

---

## Challenges Solved

| Challenge | Solution |
|---|---|
| `ERROR 1290` — secure_file_priv restriction | Used `docker cp` to move files into `/var/lib/mysql-files/` |
| `ERROR 1452` — FK constraint violations | Enforced strict dependency-based loading order |
| Docker path isolation | Switched from `LOAD DATA LOCAL INFILE` to container-internal paths |
| Duplicate data on re-runs | Added `TRUNCATE` before each load in development mode |
| Python module import errors | Used `python -m` invocation with proper `src` package structure |

---

## Future Roadmap

- [ ] Add FastAPI layer for REST access to analytics
- [ ] Implement incremental loading (avoid full truncate on re-run)
- [ ] Add data validation layer (Great Expectations or Pandera)
- [ ] Deploy dashboard to Streamlit Cloud
- [ ] Add query performance optimization (indexing strategy)
- [ ] Implement structured logging (loguru)

---

## Author

**Amin Ahmed**
GitHub: [github.com/aminah7med](https://github.com/aminah7med)

---

*Built as a real-world data engineering portfolio project — covering ingestion, modeling, backend architecture, analytics, and visualization.*