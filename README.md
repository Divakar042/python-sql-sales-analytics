# AI-Based Sales Data Analysis & Prediction System

A beginner-friendly portfolio project using **Python, MySQL, Pandas, Matplotlib, Scikit-learn and Streamlit**. It stores sales transactions in MySQL, analyzes revenue and product performance, and demonstrates a basic monthly sales forecast with Linear Regression.

> **Data notice:** The included records are synthetic sample data for learning and demonstration. Predictions are educational estimates, not business guarantees.

## Features
- Relational MySQL database for customers, products and sales.
- SQL joins and aggregation for revenue by product and city.
- Python/Pandas analysis of monthly sales.
- Streamlit dashboard with KPIs and charts.
- Basic Linear Regression forecast using monthly historical revenue.

## Project structure
```
python-sql-sales-analytics/
├── app.py
├── db.py
├── analysis.py
├── forecast.py
├── schema.sql
├── seed.sql
├── requirements.txt
├── .env.example
└── .gitignore
```

## 1. Requirements
- Python 3.10+
- MySQL Server 8+
- pip

## 2. Create the database
Open MySQL Workbench or the MySQL command line and run:
```sql
SOURCE schema.sql;
SOURCE seed.sql;
```
Run these commands from the directory containing the SQL files. Alternatively, open and execute each file in MySQL Workbench.

## 3. Configure database credentials
Copy `.env.example` to `.env` and update the values for your local MySQL setup. Do not commit your real credentials.
```bash
cp .env.example .env
```

## 4. Install and run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit.

## 5. What to explore
- Revenue by product and city.
- Monthly revenue trend.
- Total orders, units sold and total revenue.
- A simple forecast for the next three months.

## How the forecast works
The app groups transactions into monthly revenue totals and fits Scikit-learn's `LinearRegression` model against a sequential month index. It is intentionally a small introductory ML example. It does not model holidays, promotions, seasonality or external business factors. Use more historical data and evaluate forecast errors before any real business use.

## SQL concepts demonstrated
Primary keys, foreign keys, joins, `GROUP BY`, `SUM`, `COUNT` and date aggregation.

## Next improvements
- Add user authentication and role-based access.
- Add date filters and CSV export.
- Compare forecasts with a holdout test set and metrics such as MAE.
- Deploy the dashboard with secrets managed outside source control.

## Author
Divakar K — learning project for Python, SQL, data analysis and introductory machine learning.
