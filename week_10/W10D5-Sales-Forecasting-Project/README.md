# W10D5 – Sales Forecasting & Analytics Dashboard

## Project Overview

An end-to-end sales forecasting and analytics project developed
as part of the Cynaris Solutions Data Analyst Internship.

The project integrates historical sales analysis, time series
forecasting, model comparison, anomaly detection, and an
interactive Streamlit dashboard.

## Project Information

- Developer: Praveen Kumar M
- Organization: Cynaris Solutions Pvt. Ltd.
- Programme: Data Analyst Intern – 3 Months
- Week: 10
- Day: 5
- Topic: Sales Forecasting Dashboard

## Objectives

- Analyze historical sales trends and seasonality.
- Compare ARIMA and Prophet forecasting models.
- Select the best model using evaluation metrics.
- Generate monthly sales forecasts for 2026.
- Identify potential sales anomalies.
- Develop an interactive analytics dashboard.
- Provide actionable business recommendations.

## Technology Stack

- Python 3.14.4
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Prophet
- Plotly
- Streamlit
- Jupyter Notebook
- VS Code
- WSL Ubuntu
- Git and GitHub

## Dataset Information

| Attribute | Details |
|---|---|
| Dataset | monthly_sales.csv |
| Dataset Type | Synthetic |
| Historical Records | 60 |
| Historical Period | January 2021 – December 2025 |
| Frequency | Monthly |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Training Records | 48 |
| Testing Records | 12 |
| Forecast Records | 12 |

## Historical Sales Performance

| Metric | Value |
|---|---:|
| Total Historical Sales | 1,042,576.58 |
| Average Monthly Sales | 17,376.28 |
| Highest Sales | 25,658.04 |
| Lowest Sales | 9,060.24 |

### Annual Sales

| Year | Total Sales | YoY Growth |
|---|---:|---:|
| 2021 | 139,620.83 | N/A |
| 2022 | 167,714.01 | 20.12% |
| 2023 | 208,143.99 | 24.11% |
| 2024 | 243,417.41 | 16.95% |
| 2025 | 283,680.34 | 16.54% |

## Project Methodology

1. Dataset loading and integrity validation.
2. Exploratory data analysis.
3. Chronological train-test split.
4. ARIMA (1,1,1) model development.
5. Prophet model development.
6. Forecasting model performance comparison.
7. Champion model selection using lowest RMSE.
8. Final model training using all historical records.
9. Twelve-month sales forecasting.
10. Residual-based Isolation Forest anomaly detection.
11. CSV result exports.
12. Interactive Streamlit dashboard development.
13. Dashboard testing and final project validation.

## Forecasting Model Comparison

| Metric | ARIMA (1,1,1) | Prophet |
|---|---:|---:|
| MAE | 1,677.16 | 556.37 |
| RMSE | 1,990.88 | 621.77 |
| MAPE | 7.16% | 2.32% |
| R2 | -0.4796 | 0.8557 |
| Rank | 2 | 1 |

### Champion Model

Prophet was selected as the champion model based on its
lowest RMSE and superior performance on the 2025 test period.

- RMSE Improvement: 68.77%
- MAE Improvement: 66.83%
- MAPE Improvement: 67.60%
- Prediction Interval Coverage: 91.67%

## 2026 Sales Forecast

| Metric | Forecast |
|---|---:|
| Selected Model | Prophet |
| Forecast Period | January – December 2026 |
| Annual Forecast | 320,647.88 |
| Average Monthly Forecast | 26,720.66 |
| Projected Annual Growth | 13.03% |
| Highest Forecast | 29,465.88 |
| Peak Month | April |
| Lowest Forecast | 24,394.28 |
| Lowest Month | October |
| Prediction Interval | 95% |

## Anomaly Detection

Isolation Forest was applied to historical sales residuals
to identify potential unusual sales observations.

| Metric | Result |
|---|---:|
| Total Records | 60 |
| Normal Records | 57 |
| Potential Anomalies | 3 |
| Anomaly Rate | 5.00% |

### Detected Anomalies

| Date | Actual Sales | Deviation |
|---|---:|---:|
| August 2022 | 12,200.67 | -9.71% |
| September 2022 | 13,659.19 | +10.98% |
| February 2023 | 17,944.67 | +6.60% |

These observations represent potential anomalies and require
further investigation before business conclusions are drawn.

## Dashboard Features

The Streamlit dashboard contains seven interactive sections:

1. Executive Overview
2. Historical Analysis
3. Model Comparison
4. Sales Forecast 2026
5. Anomaly Detection
6. Business Recommendations
7. Download Center

### Interactive Functionalities

- Historical year filtering.
- Forecast month range filtering.
- Model evaluation metric selection.
- Interactive Plotly visualizations.
- Dynamic KPI cards.
- Forecast prediction intervals.
- Historical anomaly highlighting.
- Seven downloadable CSV files.

## Business Recommendations

- Prepare inventory and staffing for the expected April peak.
- Adjust inventory and evaluate promotions during October.
- Use projected annual growth for revenue planning.
- Monitor forecast errors and periodically retrain Prophet.
- Investigate potential historical sales anomalies.
- Use prediction intervals for risk and scenario planning.

## Generated Outputs

| File | Records |
|---|---:|
| annual_sales_summary.csv | 5 |
| model_comparison.csv | 2 |
| actual_vs_predicted.csv | 12 |
| sales_forecast_2026.csv | 12 |
| anomaly_detection_results.csv | 60 |
| detected_anomalies.csv | 3 |

All generated CSV files are available in the `outputs/` folder.

## Dashboard Evidence

### Executive Overview

![Executive Overview](evidence/01_executive_overview.png)

### Historical Analysis

![Historical Analysis](evidence/02_historical_analysis.png)

### Model Comparison

![Model Comparison](evidence/03_model_comparison.png)

### Sales Forecast 2026

![Sales Forecast](evidence/04_sales_forecast_2026.png)

### Forecast Filter

![Forecast Filter](evidence/05_forecast_filter.png)

### Anomaly Detection

![Anomaly Detection](evidence/06_anomaly_detection.png)

### Business Recommendations

![Business Recommendations](evidence/07_business_recommendations.png)

### Download Center

![Download Center](evidence/08_download_center.png)

## Installation and Execution

The project was developed and tested using WSL Ubuntu.

Activate the existing Python environment:

```bash
source ~/.prophet_env/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application from the project directory:

```bash
python -m streamlit run app.py
```

Open the dashboard:

http://localhost:8501

## Testing and Validation

| Validation | Result |
|---|---:|
| Total Automated Checks | 21 |
| Passed Checks | 21 |
| Failed Checks | 0 |
| Success Rate | 100% |
| Dashboard Sections Verified | 7/7 |
| CSV Downloads Verified | 7/7 |
| Evidence Screenshots | 8 |
| Final Validation | PASS |

## Project Limitations

- The project uses a synthetic sales dataset.
- Only 60 historical monthly observations are available.
- Model selection is based on one 12-month test period.
- Actual 2026 sales are unavailable for forecast validation.
- External business factors are not included.
- Detected anomalies are not independently verified.
- The dashboard uses precomputed CSV outputs rather than
  live streaming data.

## Future Improvements

- Integrate real-world sales datasets.
- Implement rolling time series cross-validation.
- Compare additional forecasting models.
- Include pricing, promotions, and external demand factors.
- Automate model retraining and forecast generation.
- Implement live database integration and cloud deployment.

## Conclusion

The project successfully integrates time series forecasting,
model evaluation, anomaly detection, and interactive business
analytics into a unified dashboard.

Prophet achieved the best forecasting performance with a
MAPE of 2.32% and projected annual sales growth of 13.03%.

All 21 final validation checks passed, and all seven dashboard
sections and CSV download functionalities were verified.

## Author

Praveen Kumar M

Data Analyst Intern – Cynaris Solutions Pvt. Ltd.