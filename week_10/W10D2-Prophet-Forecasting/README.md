# W10D2 – Prophet Forecasting on Indian Market Data

## Project Overview

This project implements time series forecasting using Prophet to analyze synthetic Indian retail sales, identify seasonal patterns, incorporate Indian holidays, and generate a 90-day sales forecast.

## Objectives

- Perform data quality validation and exploratory data analysis.
- Analyze weekly and yearly seasonality.
- Train a Prophet model with Indian holiday effects.
- Evaluate forecasting performance.
- Generate future forecasts with 95% prediction intervals.

## Dataset

- Dataset: `indian_retail_sales.csv`
- Type: Synthetic Indian retail sales data
- Period: January 2022 – December 2025
- Total records: 1,461
- Frequency: Daily
- Missing values: 0
- Duplicate records: 0

## Technology Stack

- Python 3.14.4
- Prophet 1.5.0
- Pandas 3.1.2
- NumPy 2.5.5
- Matplotlib
- Scikit-learn
- CmdStanPy
- WSL Ubuntu
- Jupyter Notebook

## Methodology

1. Generate and validate the dataset.
2. Perform exploratory data analysis.
3. Analyze weekly and monthly sales patterns.
4. Split data chronologically into 1,371 training and 90 testing records.
5. Train Prophet with linear growth, additive seasonality, and Indian holidays.
6. Evaluate predictions against actual test values.
7. Retrain using all historical records.
8. Generate and export a 90-day forecast.

## Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 834.23 |
| RMSE | 1066.66 |
| MAPE | 2.78% |
| Prediction Interval Coverage | 91.11% |

## Forecast Results

Forecast period: January 1 – March 31, 2026.

| Metric | Result |
|---|---:|
| Forecast Days | 90 |
| Total Forecasted Sales | INR 3,206,801.41 |
| Average Daily Sales | INR 35,631.13 |
| Minimum Daily Sales | INR 30,933.22 |
| Maximum Daily Sales | INR 42,739.53 |

## Key Findings

- Monday recorded the highest average weekday sales.
- Thursday recorded the lowest average weekday sales.
- April recorded the highest average monthly sales.
- September recorded the lowest average monthly sales.
- The model captured an increasing trend, seasonal patterns, and positive holiday effects.

## Project Deliverables

### Dataset

- `data/indian_retail_sales.csv`

### Visualizations

- `evidence/01_sales_trend.png`
- `evidence/02_seasonality_analysis.png`
- `evidence/03_actual_vs_predicted.png`
- `evidence/04_prophet_components.png`
- `evidence/05_future_forecast.png`

### Output Files

- `outputs/actual_vs_predicted.csv`
- `outputs/model_evaluation.csv`
- `outputs/sales_forecast_2026.csv`

## Technical Challenges and Resolution

Windows Smart App Control blocked the Prophet CmdStan backend DLL, preventing model training.

The issue was resolved by configuring a dedicated Python virtual environment in WSL Ubuntu and connecting it to VS Code through a Jupyter kernel.

Model training and prediction were successfully verified without disabling Windows security settings.

## Execution Instructions

1. Configure a Python environment in WSL Ubuntu.
2. Install the required libraries using pip.
3. Open `prophet_forecasting.ipynb` in VS Code.
4. Select the configured Prophet Python kernel.
5. Run all notebook cells sequentially.

## Limitations

- The dataset is synthetic and does not represent actual Indian retail market performance.
- The observed prediction interval coverage was below the configured 95%.
- Forecast accuracy on real-world market data has not been established.

## Conclusion

The project successfully demonstrates Prophet-based time series forecasting with trend analysis, seasonality, Indian holiday effects, model evaluation, and future sales predictions. The model achieved a MAPE of 2.78% on the synthetic test dataset.

## Author

Praveen Kumar M  
Data Analyst Intern  
Cynaris Solutions Pvt. Ltd.  
Week 10 – Day 2