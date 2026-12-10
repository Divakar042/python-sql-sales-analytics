"""Streamlit dashboard for sales analytics and introductory forecasting."""
import matplotlib.pyplot as plt
import streamlit as st

from analysis import load_sales, monthly_revenue, revenue_by_city, revenue_by_product
from forecast import forecast_next_months

st.set_page_config(page_title="Sales Analytics Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Analytics & Prediction")
st.caption("Python + MySQL + Pandas + Scikit-learn | Demonstration project using synthetic data")

try:
    sales = load_sales()
    if sales.empty:
        st.warning("No sales records found. Run schema.sql and seed.sql first.")
        st.stop()

    total_revenue = sales["revenue"].sum()
    total_orders = sales["sale_id"].nunique()
    units_sold = int(sales["quantity"].sum())
    average_order = total_revenue / total_orders if total_orders else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total revenue", f"₹{total_revenue:,.0f}")
    col2.metric("Orders", f"{total_orders:,}")
    col3.metric("Units sold", f"{units_sold:,}")
    col4.metric("Average order value", f"₹{average_order:,.0f}")

    st.subheader("Monthly revenue")
    monthly = monthly_revenue(sales)
    fig, ax = plt.subplots()
    ax.plot(monthly["month"], monthly["revenue"], marker="o")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (₹)")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    left, right = st.columns(2)
    with left:
        st.subheader("Revenue by product")
        products = revenue_by_product()
        if not products.empty:
            st.bar_chart(products.set_index("product_name")["revenue"])
            st.dataframe(products, use_container_width=True, hide_index=True)
    with right:
        st.subheader("Revenue by city")
        cities = revenue_by_city()
        if not cities.empty:
            st.bar_chart(cities.set_index("city")["revenue"])
            st.dataframe(cities, use_container_width=True, hide_index=True)

    st.subheader("Next 3 months: basic ML forecast")
    if len(monthly) >= 2:
        forecast = forecast_next_months(monthly, periods=3)
        st.dataframe(forecast, use_container_width=True, hide_index=True)
        st.caption(
            "Linear Regression is used as a simple trend baseline. "
            "This is an educational estimate, not a production forecast."
        )
    else:
        st.info("Add at least two months of sales history to generate a forecast.")

    with st.expander("View transaction data"):
        st.dataframe(sales, use_container_width=True, hide_index=True)

except Exception as exc:
    st.error("Could not load the dashboard. Check your MySQL service and .env settings.")
    st.code(str(exc))
