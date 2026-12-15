# W10D1 – Time Series Analysis: Trends, Seasonality and ARIMA

## Project Overview

This project analyzes monthly sales trends, seasonal patterns, stationarity, and future sales using an ARIMA forecasting model.

## Dataset

- Type: Synthetic monthly sales data
- Period: January 2021 – December 2025
- Records: 60
- Missing values: 0
- Duplicate records: 0
- Training records: 48
- Testing records: 12

## Technologies Used

- Python 3.11.9
- Pandas and NumPy
- Matplotlib
- Statsmodels
- SciPy
- Scikit-learn
- Jupyter Notebook

## Completed Tasks

- Dataset generation and quality validation
- Trend and moving average analysis
- Additive seasonal decomposition
- ADF stationarity testing
- First-order differencing
- Chronological train-test split
- ACF and PACF analysis
- Custom ARIMA(1,1,1) model training
- Seasonal Naive model comparison
- 12-month sales forecasting
- CSV export and evidence generation

## Stationarity Results

| Metric        | Before Differencing | After Differencing |
| ------------- | ------------------: | -----------------: |
| ADF Statistic |              1.1578 |            -7.4687 |
| P-value       |            0.995681 |    Approximately 0 |
| Conclusion    |      Non-stationary |         Stationary |

## Model Evaluation

| Model          |     MAE |    RMSE |   MAPE |
| -------------- | ------: | ------: | -----: |
| ARIMA(1,1,1)   | 1706.89 | 2032.35 |  7.00% |
| Seasonal Naive | 3355.24 | 3415.35 | 14.30% |

ARIMA achieved lower forecasting errors across all three evaluation metrics.

## 2026 Forecast Results

- Forecast period: January – December 2026
- Total forecasted sales: 302,390.65
- Average monthly forecast: 25,199.22
- Model convergence: Successful

## Technical Challenge

Windows Application Control blocked the compiled Statsmodels ARIMA modules. A custom ARIMA implementation using NumPy and SciPy conditional least squares was developed without modifying Windows security settings or existing dependencies.

## Deliverables

- Time series analysis notebook
- Monthly sales dataset
- Actual vs predicted sales CSV
- Model comparison CSV
- 2026 sales forecast CSV
- Six visualization evidence images

## Limitations and Future Improvements

- The dataset is synthetic.
- The custom estimation method is not identical to Statsmodels maximum likelihood estimation.
- Non-seasonal ARIMA does not fully capture annual seasonal fluctuations.
- Future improvements include SARIMA, forecast confidence intervals, and real-world dataset validation.

## Conclusion

Successfully completed time series analysis, stationarity testing, ARIMA forecasting, model evaluation, and result documentation.
