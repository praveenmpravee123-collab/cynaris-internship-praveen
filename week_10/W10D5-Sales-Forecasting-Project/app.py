import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.25);
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 28px;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    historical = pd.read_csv(
        DATA_DIR / "monthly_sales.csv",
        parse_dates=["Date"]
    )

    annual = pd.read_csv(
        OUTPUT_DIR / "annual_sales_summary.csv"
    )

    models = pd.read_csv(
        OUTPUT_DIR / "model_comparison.csv"
    )

    predictions = pd.read_csv(
        OUTPUT_DIR / "actual_vs_predicted.csv",
        parse_dates=["Date"]
    )

    forecast = pd.read_csv(
        OUTPUT_DIR / "sales_forecast_2026.csv",
        parse_dates=["Date"]
    )

    anomalies = pd.read_csv(
        OUTPUT_DIR / "anomaly_detection_results.csv",
        parse_dates=["Date"]
    )

    detected = pd.read_csv(
        OUTPUT_DIR / "detected_anomalies.csv",
        parse_dates=["Date"]
    )

    return (
        historical, annual, models,
        predictions, forecast, anomalies, detected
    )


try:
    (
        historical, annual, models,
        predictions, forecast, anomalies, detected
    ) = load_data()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()

# --------------------------------------------------
# GLOBAL KPIs
# --------------------------------------------------

best = models.sort_values("RMSE").iloc[0]

total_historical = historical["Sales"].sum()
total_forecast = forecast["Forecast_Sales"].sum()
average_forecast = forecast["Forecast_Sales"].mean()

sales_2025 = historical.loc[
    historical["Date"].dt.year == 2025,
    "Sales"
].sum()

growth = (
    (total_forecast - sales_2025) / sales_2025
) * 100

anomaly_rate = len(detected) / len(historical) * 100

peak = forecast.loc[
    forecast["Forecast_Sales"].idxmax()
]

lowest = forecast.loc[
    forecast["Forecast_Sales"].idxmin()
]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 Navigation")

page = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Executive Overview",
        "Historical Analysis",
        "Model Comparison",
        "Sales Forecast 2026",
        "Anomaly Detection",
        "Business Recommendations",
        "Download Center"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.write("**Programme:** Data Analyst Intern")
st.sidebar.write("**Project:** Week 10 Day 5")
st.sidebar.write("**Developer:** Praveen Kumar M")
st.sidebar.write("**Historical Period:** 2021–2025")
st.sidebar.write("**Forecast Period:** 2026")
st.sidebar.write("**Best Model:** Prophet")

st.sidebar.divider()

st.sidebar.success("Data loaded successfully")

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("📈 Sales Forecasting & Analytics Dashboard")

st.caption(
    "Cynaris Solutions | Week 10 Final Project | "
    "Time Series Forecasting and Anomaly Detection"
)

st.divider()

# --------------------------------------------------
# EXECUTIVE OVERVIEW
# --------------------------------------------------

if page == "Executive Overview":

    st.header("Executive Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Historical Sales",
        f"{total_historical:,.2f}"
    )

    c2.metric(
        "2026 Forecast",
        f"{total_forecast:,.2f}",
        f"{growth:.2f}% vs 2025"
    )

    c3.metric(
        "Average Monthly Forecast",
        f"{average_forecast:,.2f}"
    )

    c4.metric(
        "Potential Anomalies",
        len(detected)
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Champion Model", best["Model"])

    c2.metric(
        "Model MAPE",
        f"{best['MAPE (%)']:.2f}%"
    )

    c3.metric(
        "Model RMSE",
        f"{best['RMSE']:,.2f}"
    )

    c4.metric(
        "Model R²",
        f"{best['R2']:.4f}"
    )

    st.subheader("Historical Sales and Future Forecast")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=historical["Date"],
        y=historical["Sales"],
        mode="lines",
        name="Historical Sales",
        line=dict(color="#2563EB", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=forecast["Date"],
        y=forecast["Upper_Bound"],
        mode="lines",
        line=dict(width=0),
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=forecast["Date"],
        y=forecast["Lower_Bound"],
        mode="lines",
        line=dict(width=0),
        fill="tonexty",
        fillcolor="rgba(16,185,129,0.18)",
        name="95% Prediction Interval"
    ))

    fig.add_trace(go.Scatter(
        x=forecast["Date"],
        y=forecast["Forecast_Sales"],
        mode="lines+markers",
        name="2026 Forecast",
        line=dict(
            color="#10B981",
            width=3,
            dash="dash"
        )
    ))

    fig.update_layout(
        height=480,
        xaxis_title="Date",
        yaxis_title="Sales",
        hovermode="x unified"
    )

    st.plotly_chart(fig, width="stretch")

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            annual,
            x="Year",
            y="Total Sales",
            title="Annual Sales Performance",
            color_discrete_sequence=["#2563EB"]
        )

        st.plotly_chart(fig, width="stretch")

    with right:

        fig = px.pie(
            names=["Normal", "Potential Anomaly"],
            values=[
                len(historical) - len(detected),
                len(detected)
            ],
            hole=0.65,
            title="Historical Anomaly Distribution",
            color_discrete_sequence=[
                "#10B981", "#EF4444"
            ]
        )

        st.plotly_chart(fig, width="stretch")

    st.info(
        "Prophet achieved the lowest RMSE among the "
        "two evaluated models and was selected for "
        "the 2026 forecast."
    )

# --------------------------------------------------
# HISTORICAL ANALYSIS
# --------------------------------------------------

elif page == "Historical Analysis":

    st.header("Historical Sales Analysis")

    years = sorted(
        historical["Date"].dt.year.unique().tolist()
    )

    selected_years = st.multiselect(
        "Select Years",
        years,
        default=years
    )

    filtered = historical[
        historical["Date"].dt.year.isin(selected_years)
    ].copy()

    if filtered.empty:
        st.warning("Please select at least one year.")
        st.stop()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Records", len(filtered))

    c2.metric(
        "Total Sales",
        f"{filtered['Sales'].sum():,.2f}"
    )

    c3.metric(
        "Average Sales",
        f"{filtered['Sales'].mean():,.2f}"
    )

    c4.metric(
        "Highest Sales",
        f"{filtered['Sales'].max():,.2f}"
    )

    fig = px.line(
        filtered,
        x="Date",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig, width="stretch")

    filtered_annual = annual[
        annual["Year"].isin(selected_years)
    ]

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            filtered_annual,
            x="Year",
            y="Total Sales",
            title="Annual Sales"
        )

        st.plotly_chart(fig, width="stretch")

    with right:

        fig = px.histogram(
            filtered,
            x="Sales",
            nbins=15,
            title="Sales Distribution",
            color_discrete_sequence=["#8B5CF6"]
        )

        st.plotly_chart(fig, width="stretch")

    monthly = filtered.groupby(
        filtered["Date"].dt.month
    )["Sales"].mean().reset_index()

    monthly.columns = ["Month", "Average Sales"]

    fig = px.line(
        monthly,
        x="Month",
        y="Average Sales",
        markers=True,
        title="Monthly Seasonality"
    )

    fig.update_xaxes(dtick=1)

    st.plotly_chart(fig, width="stretch")

    st.subheader("Annual Sales Summary")

    st.dataframe(
        filtered_annual.round(2),
        width="stretch",
        hide_index=True
    )

    st.subheader("Historical Sales Records")

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

# --------------------------------------------------
# MODEL COMPARISON
# --------------------------------------------------

elif page == "Model Comparison":

    st.header("Forecasting Model Comparison")

    st.success(
        f"Champion Model: {best['Model']} "
        "(Selected using lowest RMSE)"
    )

    arima = models[
        models["Model"].str.contains("ARIMA")
    ].iloc[0]

    prophet = models[
        models["Model"] == "Prophet"
    ].iloc[0]

    improvement = (
        (arima["RMSE"] - prophet["RMSE"])
        / arima["RMSE"]
    ) * 100

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "ARIMA RMSE",
        f"{arima['RMSE']:,.2f}"
    )

    c2.metric(
        "Prophet RMSE",
        f"{prophet['RMSE']:,.2f}"
    )

    c3.metric(
        "RMSE Improvement",
        f"{improvement:.2f}%"
    )

    st.dataframe(
        models.round(4),
        width="stretch",
        hide_index=True
    )

    metric = st.selectbox(
        "Select Evaluation Metric",
        ["MAE", "RMSE", "MAPE (%)", "R2"]
    )

    fig = px.bar(
        models,
        x="Model",
        y=metric,
        color="Model",
        text_auto=".2f",
        title=f"Model Comparison - {metric}",
        color_discrete_map={
            "Prophet": "#10B981",
            "ARIMA (1,1,1)": "#F59E0B"
        }
    )

    st.plotly_chart(fig, width="stretch")

    fig = go.Figure()

    for column, name, color in [
        ("Actual", "Actual Sales", "#2563EB"),
        ("ARIMA_Predicted", "ARIMA", "#F59E0B"),
        ("Prophet_Predicted", "Prophet", "#10B981")
    ]:

        fig.add_trace(go.Scatter(
            x=predictions["Date"],
            y=predictions[column],
            mode="lines+markers",
            name=name,
            line=dict(color=color, width=3)
        ))

    fig.update_layout(
        title="Actual vs Predicted Sales - 2025",
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(fig, width="stretch")

    coverage = (
        (
            predictions["Actual"]
            >= predictions["Lower_Bound"]
        )
        &
        (
            predictions["Actual"]
            <= predictions["Upper_Bound"]
        )
    ).mean() * 100

    st.metric(
        "Prophet Prediction Interval Coverage",
        f"{coverage:.2f}%"
    )

    st.info(
        "Both models were evaluated using the same "
        "12-month chronological test period."
    )

# --------------------------------------------------
# SALES FORECAST 2026
# --------------------------------------------------

elif page == "Sales Forecast 2026":

    st.header("2026 Sales Forecast")

    st.caption(
        "Generated using Prophet trained on "
        "60 historical monthly records."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Annual Forecast",
        f"{total_forecast:,.2f}"
    )

    c2.metric(
        "Projected Growth",
        f"{growth:.2f}%"
    )

    c3.metric(
        f"Peak - {peak['Date'].strftime('%B')}",
        f"{peak['Forecast_Sales']:,.2f}"
    )

    c4.metric(
        f"Lowest - {lowest['Date'].strftime('%B')}",
        f"{lowest['Forecast_Sales']:,.2f}"
    )

    month_range = st.slider(
        "Select Forecast Month Range",
        min_value=1,
        max_value=12,
        value=(1, 12)
    )

    selected_forecast = forecast[
        forecast["Date"].dt.month.between(
            month_range[0], month_range[1]
        )
    ]

    st.metric(
        "Selected Period Forecast",
        f"{selected_forecast['Forecast_Sales'].sum():,.2f}"
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=selected_forecast["Date"],
        y=selected_forecast["Upper_Bound"],
        mode="lines",
        line=dict(width=0),
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=selected_forecast["Date"],
        y=selected_forecast["Lower_Bound"],
        mode="lines",
        line=dict(width=0),
        fill="tonexty",
        fillcolor="rgba(16,185,129,0.20)",
        name="95% Prediction Interval"
    ))

    fig.add_trace(go.Scatter(
        x=selected_forecast["Date"],
        y=selected_forecast["Forecast_Sales"],
        mode="lines+markers",
        name="Forecast Sales",
        line=dict(color="#10B981", width=3)
    ))

    fig.update_layout(
        title="Monthly Sales Forecast",
        height=450,
        hovermode="x unified",
        yaxis_title="Sales"
    )

    st.plotly_chart(fig, width="stretch")

    fig = px.bar(
        selected_forecast,
        x="Date",
        y="Forecast_Sales",
        title="Monthly Forecast Comparison",
        color_discrete_sequence=["#10B981"]
    )

    st.plotly_chart(fig, width="stretch")

    st.dataframe(
        selected_forecast.round(2),
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download Selected Forecast",
        selected_forecast.to_csv(index=False),
        file_name="selected_sales_forecast.csv",
        mime="text/csv"
    )

    st.warning(
        "Forecast values are estimates based on "
        "historical data, not actual 2026 sales."
    )

# --------------------------------------------------
# ANOMALY DETECTION
# --------------------------------------------------

elif page == "Anomaly Detection":

    st.header("Sales Anomaly Detection")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Records", len(anomalies))

    c2.metric(
        "Normal Records",
        len(anomalies) - len(detected)
    )

    c3.metric(
        "Potential Anomalies",
        len(detected)
    )

    c4.metric(
        "Anomaly Rate",
        f"{anomaly_rate:.2f}%"
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=anomalies["Date"],
        y=anomalies["Sales"],
        mode="lines",
        name="Actual Sales",
        line=dict(color="#2563EB")
    ))

    fig.add_trace(go.Scatter(
        x=anomalies["Date"],
        y=anomalies["Expected_Sales"],
        mode="lines",
        name="Expected Sales",
        line=dict(
            color="#10B981",
            dash="dash"
        )
    ))

    fig.add_trace(go.Scatter(
        x=detected["Date"],
        y=detected["Sales"],
        mode="markers",
        name="Potential Anomaly",
        marker=dict(color="#EF4444", size=13)
    ))

    fig.update_layout(
        title="Historical Sales Anomalies",
        height=450
    )

    st.plotly_chart(fig, width="stretch")

    fig = px.scatter(
        anomalies,
        x="Date",
        y="Residual",
        color="Status",
        title="Residual-Based Anomaly Detection",
        color_discrete_map={
            "Normal": "#2563EB",
            "Anomaly": "#EF4444"
        },
        hover_data=[
            "Sales",
            "Expected_Sales",
            "Deviation_Percentage"
        ]
    )

    fig.add_hline(
        y=0,
        line_dash="dash"
    )

    st.plotly_chart(fig, width="stretch")

    st.subheader("Detected Anomaly Records")

    st.dataframe(
        detected[
            [
                "Date",
                "Sales",
                "Expected_Sales",
                "Residual",
                "Deviation_Percentage",
                "Anomaly_Score",
                "Status"
            ]
        ].round(4),
        width="stretch",
        hide_index=True
    )

    st.warning(
        "Isolation Forest uses a configured 5% "
        "contamination rate. These are potential "
        "anomalies, not independently confirmed events."
    )

# --------------------------------------------------
# BUSINESS RECOMMENDATIONS
# --------------------------------------------------

elif page == "Business Recommendations":

    st.header("Business Insights & Recommendations")

    st.subheader("1. Revenue Planning")

    st.write(
        f"The projected annual sales for 2026 are "
        f"{total_forecast:,.2f}, representing "
        f"{growth:.2f}% growth compared with 2025."
    )

    st.subheader("2. Inventory Optimization")

    st.write(
        f"{peak['Date'].strftime('%B')} is the "
        f"highest forecast month with estimated "
        f"sales of {peak['Forecast_Sales']:,.2f}. "
        "Consider preparing inventory and staffing "
        "before the expected seasonal peak."
    )

    st.subheader("3. Seasonal Demand Management")

    st.write(
        f"{lowest['Date'].strftime('%B')} is the "
        "lowest forecast month. Consider adjusting "
        "inventory and evaluating targeted promotions."
    )

    st.subheader("4. Forecasting Strategy")

    st.write(
        f"Prophet achieved a test MAPE of "
        f"{best['MAPE (%)']:.2f}%. Continue monitoring "
        "forecast errors and retrain the model as "
        "new monthly sales data becomes available."
    )

    st.subheader("5. Anomaly Monitoring")

    st.write(
        f"{len(detected)} potential historical anomalies "
        "were identified. Investigate possible causes "
        "such as demand changes, promotions, supply "
        "disruptions or data quality issues."
    )

    st.subheader("6. Risk Management")

    st.write(
        "Use prediction intervals for scenario planning "
        "instead of relying exclusively on point forecasts."
    )

    st.divider()

    st.subheader("Project Limitations")

    st.markdown("""
    - The project uses a synthetic monthly sales dataset.
    - Only 60 historical observations are available.
    - Model selection is based on one 12-month test period.
    - No actual 2026 sales data is available for validation.
    - External factors such as pricing and promotions
      are not included in the forecasting model.
    - Anomaly labels are not independently verified.
    - The dashboard uses precomputed CSV outputs,
      not live streaming data.
    """)

# --------------------------------------------------
# DOWNLOAD CENTER
# --------------------------------------------------

elif page == "Download Center":

    st.header("Download Center")

    st.write(
        "Download the project datasets and "
        "analytical results."
    )

    files = {
        "Historical Sales Dataset":
            DATA_DIR / "monthly_sales.csv",

        "Annual Sales Summary":
            OUTPUT_DIR / "annual_sales_summary.csv",

        "Model Comparison":
            OUTPUT_DIR / "model_comparison.csv",

        "Actual vs Predicted":
            OUTPUT_DIR / "actual_vs_predicted.csv",

        "2026 Sales Forecast":
            OUTPUT_DIR / "sales_forecast_2026.csv",

        "Anomaly Detection Results":
            OUTPUT_DIR / "anomaly_detection_results.csv",

        "Detected Anomalies":
            OUTPUT_DIR / "detected_anomalies.csv"
    }

    for label, path in files.items():

        left, right = st.columns([3, 1])

        with left:

            st.write(f"**{label}**")
            st.caption(path.name)

        with right:

            st.download_button(
                label="Download CSV",
                data=path.read_bytes(),
                file_name=path.name,
                mime="text/csv",
                key=path.name
            )

        st.divider()

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Developed by Praveen Kumar M | "
    "Cynaris Solutions - Data Analyst Internship | "
    "W10D5 Sales Forecasting Project"
)