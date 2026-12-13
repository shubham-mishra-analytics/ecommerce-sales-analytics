# E-Commerce Sales Data Pipeline & Analytics Dashboard

An end-to-end Data Analytics project built using **Python, SQL (SQLite), and Power BI** that transforms messy raw retail data into clean relational tables, executes SQL business KPI queries, and powers an interactive Power BI dashboard.

## Power BI Dashboard
![E-Commerce Sales Power BI Dashboard](dashboard_preview.png)

## Tech Stack
- **Python 3.11** (`csv`, `datetime`, `sqlite3`, `unittest`, `pathlib`)
- **SQL (SQLite)** (Joins, Aggregations, `CASE WHEN`, CTEs & Window Functions)
- **Power BI** (Star Schema Data Modeling, DAX Measures, Interactive Visuals)

## Project Structure
```text
Ecommerece sales analytics/
├── data/
│   ├── raw/raw_sales.csv
│   └── cleaned/
│       ├── orders_clean.csv
│       ├── customers_clean.csv
│       ├── products_clean.csv
│       └── ecommerce.db
├── sql/analysis_queries.sql
├── src/
│   ├── genrate_data.py
│   ├── clean_data.py
│   └── run_sql_analysis.py
├── tests/test_pipeline.py
├── dashboard_preview.png
├── ecommerce_dashboard.pbix
└── README.md
```

## Key Pipeline Steps & Results
1. **Raw Data Simulation (`src/genrate_data.py`):** Generated 512 raw e-commerce rows with realistic issues (duplicates, missing values, inconsistent date formats, invalid quantities, mixed casing).
2. **ETL & Data Cleaning (`src/clean_data.py`):** Removed 12 duplicates and 13 invalid quantity rows, fixed 29 missing fields, standardized dates to `YYYY-MM-DD`, and calculated `total_revenue`, `total_cost`, and `profit` across **487 clean orders**.
3. **SQL Analytics (`src/run_sql_analysis.py` & `sql/analysis_queries.sql`):** Loaded normalized tables (`customers`, `products`, `orders`) into SQLite and analyzed KPIs (**2,867,323** Total Revenue, **1,345,793** Total Profit, **46.94%** Profit Margin).
4. **Power BI Dashboard (`ecommerce_dashboard.pbix`):** Connected cleaned CSVs in a Star Schema model with DAX measures (`Total Revenue`, `Total Profit`, `Total Orders`, `Profit Margin %`) and interactive category/city slicers.
5. **Automated Testing (`tests/test_pipeline.py`):** Validated date parsing, text normalization, zero duplicate orders, positive quantities, and revenue accuracy (`3` passing `unittest` cases).

## How to Run
```bash
python src/genrate_data.py
python src/clean_data.py
python src/run_sql_analysis.py
python -m unittest tests/test_pipeline.py -v
```
