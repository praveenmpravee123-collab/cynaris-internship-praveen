# W9D3 - A/B Test Tracking with MLflow

## Project Overview

This project demonstrates A/B testing and experiment tracking
using MLflow to evaluate website conversion performance.

## Objectives

- Compare control and treatment groups.
- Calculate conversion rates and uplift.
- Perform statistical hypothesis testing.
- Calculate a 95% confidence interval.
- Track parameters, metrics, tags and artifacts using MLflow.

## Technologies Used

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- MLflow 3.18.0
- SQLite
- Jupyter Notebook

## Dataset

A reproducible synthetic e-commerce dataset containing
10,000 users was generated using random seed 42.

- Group A (Control): 5,000 users
- Group B (Treatment): 5,000 users
- Missing values: 0
- Duplicate records: 0
- Duplicate user IDs: 0

## Experiment Results

| Metric                  | Result                         |
| ----------------------- | ------------------------------ |
| Group A Conversions     | 479                            |
| Group B Conversions     | 615                            |
| Group A Conversion Rate | 9.58%                          |
| Group B Conversion Rate | 12.30%                         |
| Absolute Uplift         | 2.72 percentage points         |
| Relative Uplift         | 28.39%                         |
| Additional Conversions  | 136                            |
| Z-Statistic             | 4.3570                         |
| P-Value                 | 0.00001318                     |
| Significance Level      | 0.05                           |
| 95% Confidence Interval | 1.50 to 3.94 percentage points |
| Winning Variant         | Group B                        |

## Statistical Testing

A two-tailed two-proportion Z-test was performed.

- Null Hypothesis: Both conversion rates are equal.
- Alternative Hypothesis: Conversion rates are different.
- Decision: Reject the null hypothesis.
- Result: Statistically significant.

## MLflow Experiment Tracking

Experiment Name: W9D3-AB-Test-Tracking

Tracking Backend: SQLite

Three successful runs were recorded:

1. Group-A-Control
2. Group-B-Treatment
3. AB-Test-Statistical-Analysis

Parameters, metrics, tags, datasets and visualization
artifacts were logged successfully.

## Visualizations

- Conversion Rate Comparison
- Conversion Distribution
- 95% Confidence Interval

## Project Structure

```text
W9D3-AB-Test-Tracking/
├── w9d3_ab_test_tracking.ipynb
├── ab_test_data.csv
├── ab_test_summary.csv
├── mlflow.db
├── charts/
│   ├── conversion_rate.png
│   ├── conversion_distribution.png
│   └── confidence_interval.png
├── evidence/
│   ├── mlflow_experiment_runs.png
│   ├── mlflow_statistical_metrics.png
│   └── mlflow_artifacts.png
└── README.md
```

## Execution Instructions

1. Activate the Python virtual environment.
2. Open the Jupyter Notebook.
3. Execute the notebook cells sequentially.
4. When reproducing the experiment, use the newly generated
   statistical analysis run ID in the artifact logging cell.
5. Launch the MLflow UI from the project directory.

```powershell
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5003
```

Open http://127.0.0.1:5003 in a browser.

## Challenges and Solutions

- Filesystem tracking restriction:
  Resolved by switching to the SQLite backend.

- Matplotlib rendering issue:
  Resolved using the inline Matplotlib backend.

- MLflow CLI launcher error:
  Resolved using python -m mlflow.

## Limitations

The dataset is synthetic. Results demonstrate the A/B
testing workflow and do not represent actual customer
behavior or production business performance.

## Conclusion

Group B achieved a statistically significant improvement
in conversion rate within the simulated experiment.

MLflow successfully tracked experiment parameters,
statistical metrics, results and visualization artifacts.

## Author

Praveen Kumar M

Data Analyst Intern - Cynaris Solutions
