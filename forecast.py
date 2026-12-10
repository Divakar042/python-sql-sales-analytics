"""Basic monthly revenue forecast using Linear Regression."""
import pandas as pd
from sklearn.linear_model import LinearRegression


def forecast_next_months(monthly: pd.DataFrame, periods: int = 3) -> pd.DataFrame:
    """Fit a simple trend model and forecast the requested future months.

    This educational baseline does not account for seasonality, promotions,
    holidays or other external variables. At least two months are required.
    """
    if len(monthly) < 2:
        raise ValueError("At least two months of sales history are required.")

    clean = monthly.dropna(subset=["revenue"]).copy().reset_index(drop=True)
    if len(clean) < 2:
        raise ValueError("At least two valid monthly revenue values are required.")

    clean["month_number"] = range(len(clean))
    model = LinearRegression()
    model.fit(clean[["month_number"]], clean["revenue"])

    future_numbers = list(range(len(clean), len(clean) + periods))
    predictions = model.predict(pd.DataFrame({"month_number": future_numbers}))
    future_dates = pd.date_range(
        start=pd.to_datetime(clean["month"].iloc[-1]) + pd.offsets.MonthBegin(1),
        periods=periods,
        freq="MS",
    )
    return pd.DataFrame({
        "month": future_dates,
        "predicted_revenue": predictions.clip(min=0),
    })
