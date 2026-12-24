import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    page_icon="📊",
    layout="wide"
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent


# Load datasets
@st.cache_data
def load_data():
    historical = pd.read_csv(
        BASE_DIR / "data/monthly_sales.csv",
        parse_dates=["Date"]
    )

    forecast = pd.read_csv(
        BASE_DIR / "outputs/sales_forecast_2026.csv",
        parse_dates=["Date"]
    )

    comparison = pd.read_csv(
        BASE_DIR / "outputs/actual_vs_predicted.csv",
        parse_dates=["Date"]
    )

    metrics = pd.read_csv(
        BASE_DIR / "outputs/model_metrics.csv"
    )

    return historical, forecast, comparison, metrics


historical, forecast, comparison, metrics = load_data()


# Dashboard title
st.title("📊 Sales Forecasting Dashboard")

st.caption(
    "W10D4 | Prophet Forecasting | Plotly + Streamlit"
)

st.info(
    "Interactive sales forecasting dashboard based on "
    "synthetic monthly sales data from 2021 to 2025."
)


# Sidebar
st.sidebar.header("Dashboard Controls")

page = st.sidebar.radio(
    "Select Dashboard View",
    [
        "Overview",
        "Sales Forecast",
        "Model Performance",
        "Data Explorer"
    ]
)

selected_years = st.sidebar.multiselect(
    "Historical Sales Years",
    options=sorted(historical["Date"].dt.year.unique()),
    default=sorted(historical["Date"].dt.year.unique())
)

forecast_months = st.sidebar.slider(
    "Forecast Horizon (Months)",
    min_value=1,
    max_value=12,
    value=12
)

show_interval = st.sidebar.checkbox(
    "Show 95% Uncertainty Interval",
    value=True
)

st.sidebar.divider()
st.sidebar.caption("Developed by Praveen Kumar M")
st.sidebar.caption("Data Analyst Intern")


# Filter datasets
filtered_history = historical[
    historical["Date"].dt.year.isin(selected_years)
].copy()

filtered_forecast = forecast.head(forecast_months).copy()

metric = metrics.iloc[0]


# Historical and forecast chart
def create_forecast_chart():

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=filtered_history["Date"],
        y=filtered_history["Sales"],
        mode="lines+markers",
        name="Historical Sales",
        line=dict(color="#2563EB", width=2)
    ))

    if show_interval:

        fig.add_trace(go.Scatter(
            x=filtered_forecast["Date"],
            y=filtered_forecast["Upper_Bound"],
            mode="lines",
            line=dict(width=0),
            showlegend=False,
            hoverinfo="skip"
        ))

        fig.add_trace(go.Scatter(
            x=filtered_forecast["Date"],
            y=filtered_forecast["Lower_Bound"],
            mode="lines",
            line=dict(width=0),
            fill="tonexty",
            fillcolor="rgba(16,185,129,0.20)",
            name="95% Uncertainty Interval"
        ))

    fig.add_trace(go.Scatter(
        x=filtered_forecast["Date"],
        y=filtered_forecast["Forecasted_Sales"],
        mode="lines+markers",
        name="Prophet Forecast",
        line=dict(
            color="#10B981",
            width=3,
            dash="dash"
        )
    ))

    fig.update_layout(
        title="Historical Sales and Future Forecast",
        xaxis_title="Date",
        yaxis_title="Sales",
        template="plotly_white",
        hovermode="x unified",
        height=500,
        margin=dict(t=110),
        legend=dict(
            orientation="h",
            y=1.02,
            x=0
        ),
        xaxis=dict(
            rangeslider=dict(visible=True)
        )
    )

    return fig


# Monthly forecast chart
def create_monthly_chart():

    highest = filtered_forecast[
        "Forecasted_Sales"
    ].idxmax()

    lowest = filtered_forecast[
        "Forecasted_Sales"
    ].idxmin()

    colors = [
        "#10B981" if i == highest
        else "#EF4444" if i == lowest
        else "#2563EB"
        for i in filtered_forecast.index
    ]

    fig = go.Figure(go.Bar(
        x=filtered_forecast["Date"].dt.strftime("%b %Y"),
        y=filtered_forecast["Forecasted_Sales"],
        marker_color=colors,
        text=filtered_forecast["Forecasted_Sales"].map(
            lambda x: f"{x:,.0f}"
        ),
        textposition="outside"
    ))

    fig.update_layout(
        title="Monthly Sales Forecast",
        xaxis_title="Month",
        yaxis_title="Forecasted Sales",
        template="plotly_white",
        height=450,
        yaxis=dict(
            range=[
                0,
                filtered_forecast[
                    "Forecasted_Sales"
                ].max() * 1.15
            ]
        )
    )

    return fig


# Actual vs predicted chart
def create_comparison_chart():

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=comparison["Date"],
        y=comparison["Actual_Sales"],
        mode="lines+markers",
        name="Actual Sales",
        line=dict(color="#2563EB", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=comparison["Date"],
        y=comparison["Predicted_Sales"],
        mode="lines+markers",
        name="Predicted Sales",
        line=dict(
            color="#F59E0B",
            width=3,
            dash="dash"
        )
    ))

    fig.update_layout(
        title="Actual vs Predicted Sales - 2025",
        xaxis_title="Month",
        yaxis_title="Sales",
        template="plotly_white",
        hovermode="x unified",
        height=450,
        margin=dict(t=110),
        legend=dict(
            orientation="h",
            y=1.02,
            x=0
        )
    )

    return fig


# Overview page
if page == "Overview":

    st.header("Executive Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Historical Sales",
        f"{filtered_history['Sales'].sum():,.2f}"
    )

    c2.metric(
        "Forecasted Sales",
        f"{filtered_forecast['Forecasted_Sales'].sum():,.2f}"
    )

    c3.metric(
        "Average Monthly Forecast",
        f"{filtered_forecast['Forecasted_Sales'].mean():,.2f}"
    )

    c4.metric(
        "Model MAPE",
        f"{metric['MAPE (%)']:.2f}%"
    )

    st.divider()

    st.plotly_chart(
        create_forecast_chart(),
        width="stretch"
    )

    st.plotly_chart(
        create_monthly_chart(),
        width="stretch"
    )


# Sales forecast page
elif page == "Sales Forecast":

    st.header("Future Sales Forecast")

    highest = filtered_forecast.loc[
        filtered_forecast["Forecasted_Sales"].idxmax()
    ]

    lowest = filtered_forecast.loc[
        filtered_forecast["Forecasted_Sales"].idxmin()
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Forecast",
        f"{filtered_forecast['Forecasted_Sales'].sum():,.2f}"
    )

    c2.metric(
        f"Highest - {highest['Date']:%b %Y}",
        f"{highest['Forecasted_Sales']:,.2f}"
    )

    c3.metric(
        f"Lowest - {lowest['Date']:%b %Y}",
        f"{lowest['Forecasted_Sales']:,.2f}"
    )

    st.plotly_chart(
        create_forecast_chart(),
        width="stretch"
    )

    st.plotly_chart(
        create_monthly_chart(),
        width="stretch"
    )

    st.subheader("Forecast Data")

    st.dataframe(
        filtered_forecast,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        label="Download Forecast CSV",
        data=filtered_forecast.to_csv(index=False),
        file_name="sales_forecast.csv",
        mime="text/csv"
    )


# Model performance page
elif page == "Model Performance":

    st.header("Prophet Model Performance")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("MAE", f"{metric['MAE']:,.2f}")
    c2.metric("RMSE", f"{metric['RMSE']:,.2f}")
    c3.metric("MAPE", f"{metric['MAPE (%)']:.2f}%")
    c4.metric("R² Score", f"{metric['R2 Score']:.4f}")
    c5.metric(
        "Interval Coverage",
        f"{metric['Coverage (%)']:.2f}%"
    )

    st.plotly_chart(
        create_comparison_chart(),
        width="stretch"
    )

    st.subheader("Monthly Prediction Errors")

    error_fig = go.Figure(go.Bar(
        x=comparison["Date"].dt.strftime("%b %Y"),
        y=comparison["Error"],
        marker_color=[
            "#2563EB" if x >= 0 else "#EF4444"
            for x in comparison["Error"]
        ]
    ))

    error_fig.update_layout(
        title="Actual Sales Minus Predicted Sales",
        xaxis_title="Month",
        yaxis_title="Prediction Error",
        template="plotly_white",
        height=400
    )

    st.plotly_chart(
        error_fig,
        width="stretch"
    )

    st.dataframe(
        metrics,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Evaluation performed on the 2025 holdout "
        "dataset containing 12 monthly observations."
    )


# Data explorer page
elif page == "Data Explorer":

    st.header("Data Explorer")

    dataset_name = st.selectbox(
        "Select Dataset",
        [
            "Historical Sales",
            "Sales Forecast",
            "Actual vs Predicted",
            "Model Metrics"
        ]
    )

    datasets = {
        "Historical Sales": filtered_history,
        "Sales Forecast": filtered_forecast,
        "Actual vs Predicted": comparison,
        "Model Metrics": metrics
    }

    selected_data = datasets[dataset_name]

    st.write("Total Records:", len(selected_data))

    st.dataframe(
        selected_data,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        label="Download Selected Dataset",
        data=selected_data.to_csv(index=False),
        file_name=(
            dataset_name.lower().replace(" ", "_") + ".csv"
        ),
        mime="text/csv"
    )


# Footer
st.divider()

st.caption(
    "W10D4 - Forecasting Dashboard | "
    "Cynaris Solutions Internship | "
    "Developed by Praveen Kumar M"
)