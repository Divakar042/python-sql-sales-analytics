"""SQL queries and analysis helpers."""
import pandas as pd

from db import read_query


def load_sales():
    sql = """
        SELECT
            s.sale_id,
            s.sale_date,
            c.customer_name,
            c.city,
            p.product_name,
            p.category,
            s.quantity,
            s.unit_price,
            (s.quantity * s.unit_price) AS revenue
        FROM sales AS s
        JOIN customers AS c ON c.customer_id = s.customer_id
        JOIN products AS p ON p.product_id = s.product_id
        ORDER BY s.sale_date
    """
    data = read_query(sql)
    frame = pd.DataFrame(data)
    if not frame.empty:
        frame["sale_date"] = pd.to_datetime(frame["sale_date"])
        frame["revenue"] = pd.to_numeric(frame["revenue"])
    return frame


def revenue_by_product():
    sql = """
        SELECT p.product_name, SUM(s.quantity * s.unit_price) AS revenue
        FROM sales AS s
        JOIN products AS p ON p.product_id = s.product_id
        GROUP BY p.product_id, p.product_name
        ORDER BY revenue DESC
    """
    return pd.DataFrame(read_query(sql))


def revenue_by_city():
    sql = """
        SELECT c.city, SUM(s.quantity * s.unit_price) AS revenue
        FROM sales AS s
        JOIN customers AS c ON c.customer_id = s.customer_id
        GROUP BY c.city
        ORDER BY revenue DESC
    """
    return pd.DataFrame(read_query(sql))


def monthly_revenue(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.empty:
        return pd.DataFrame(columns=["month", "revenue"])
    monthly = (
        frame.set_index("sale_date")["revenue"]
        .resample("MS")
        .sum()
        .reset_index()
    )
    monthly.columns = ["month", "revenue"]
    return monthly
