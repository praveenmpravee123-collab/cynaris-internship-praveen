# W10D4 – Sales Forecasting Dashboard

## Project Overview

An interactive sales forecasting dashboard developed using
Prophet, Plotly, and Streamlit to analyze historical sales,
forecast future sales, and evaluate model performance.

## Objectives

- Analyze historical monthly sales trends.
- Generate a 12-month sales forecast.
- Evaluate forecasting model performance.
- Visualize forecast uncertainty intervals.
- Build an interactive Streamlit dashboard.
- Enable CSV downloads for business analysis.

## Dataset

- Dataset: Synthetic Monthly Sales
- Total Records: 60
- Historical Period: January 2021 – December 2025
- Forecast Period: January 2026 – December 2026
- Training Records: 48
- Testing Records: 12
- Missing Values: 0
- Duplicate Records: 0

## Technologies Used

- Python 3.14.4
- Pandas 3.1.2
- NumPy 2.5.5
- Prophet 1.5.0
- Plotly 7.2.0
- Streamlit 1.68.0
- Scikit-learn 1.9.1
- Jupyter Notebook
- VS Code
- WSL Ubuntu

## Dashboard Features

### 1. Executive Overview

- Historical sales KPI
- Total forecasted sales
- Average monthly forecast
- Model MAPE
- Historical and future sales visualization

### 2. Sales Forecast

- Monthly sales predictions
- Highest and lowest forecasted months
- 95% uncertainty intervals
- Interactive forecast charts
- Forecast CSV download

### 3. Model Performance

- MAE, RMSE, MAPE and R2 Score
- Prediction interval coverage
- Actual vs predicted sales chart
- Monthly prediction error analysis

### 4. Data Explorer

- Historical sales dataset
- Sales forecast dataset
- Actual vs predicted dataset
- Model performance metrics
- CSV download functionality

## Interactive Controls

- Historical year selection
- Forecast horizon slider
- Uncertainty interval toggle
- Dashboard page navigation
- Dataset selection and download

## Model Performance

| Metric | Result |
|---|---:|
| MAE | 556.37 |
| RMSE | 621.77 |
| MAPE | 2.32% |
| R2 Score | 0.8557 |
| Interval Coverage | 91.67% |

Evaluation was performed using the 2025 holdout dataset
containing 12 monthly observations.

## Forecast Results

| Metric | Result |
|---|---:|
| Historical Sales | 1,042,576.58 |
| Total Forecasted Sales | 320,647.88 |
| Average Monthly Forecast | 26,720.66 |
| Highest Forecast (April 2026) | 29,465.88 |
| Lowest Forecast (October 2026) | 24,394.28 |

## Exported Outputs

- actual_vs_predicted.csv
- model_metrics.csv
- sales_forecast_2026.csv

## Dashboard Testing

- Dashboard navigation: PASS
- Historical year filtering: PASS
- Forecast horizon filtering: PASS
- Uncertainty interval toggle: PASS
- Dynamic KPI updates: PASS
- Dataset record validation: PASS
- CSV download functionality: PASS

## How to Run

Install the required dependencies:

```bash
python -m pip install pandas numpy prophet plotly streamlit scikit-learn
```

Launch the dashboard from the project directory:

```bash
python -m streamlit run app.py
```

Open the dashboard:

http://localhost:8501

## Limitations

- The project uses synthetic sales data.
- Forecasts are estimates, not guaranteed business outcomes.
- Model evaluation is limited to 12 monthly test observations.
- The dashboard has been tested locally.

## Conclusion

Successfully developed an interactive sales forecasting
dashboard using Prophet, Plotly, and Streamlit.

The model achieved a MAPE of 2.32% on the synthetic test
dataset. The dashboard supports interactive forecasting
visualizations, performance monitoring, and data exploration.

## Author

**Praveen Kumar M**

Data Analyst Intern  
Cynaris Solutions Pvt. Ltd.

Week 10 – Day 4 | Forecasting Dashboard