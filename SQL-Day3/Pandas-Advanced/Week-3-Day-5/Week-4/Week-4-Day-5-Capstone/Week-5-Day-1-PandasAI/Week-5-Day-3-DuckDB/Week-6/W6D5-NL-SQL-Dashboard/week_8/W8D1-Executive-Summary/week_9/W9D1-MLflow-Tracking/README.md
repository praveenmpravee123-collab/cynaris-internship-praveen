# W9D1 – MLflow Tracking: Log DA Experiments

## 1. Project Overview

This project demonstrates MLflow experiment tracking for data analysis using the Indian Job Market dataset. Three different data preprocessing strategies were implemented, tracked, and compared using MLflow.

## 2. Objectives

- Configure a local MLflow tracking environment.
- Track data analysis experiments.
- Log parameters, metrics, tags, and artifacts.
- Compare different data cleaning strategies.
- Visualize experiment results using the MLflow UI.

## 3. Technology Stack

- Python 3.11
- MLflow 3.18.0
- Pandas 2.3.3
- NumPy 1.26.4
- Scikit-learn 1.9.1
- Matplotlib
- SQLite
- Jupyter Notebook
- VS Code

## 4. Dataset Overview

**Dataset:** job_market_india.csv

- Total records: 835
- Total columns: 6
- Duplicate records: 5
- Missing salary values: 338
- Missing locality values: 581

## 5. MLflow Configuration

- Experiment Name: Job_Market_Data_Analysis
- Experiment ID: 1
- Backend Store: SQLite
- Tracking Database: mlflow.db
- Tracking UI: http://127.0.0.1:5000

## 6. Experiments

### Experiment 1 – Baseline Analysis

- Analyzed the original dataset without preprocessing.
- Recorded missing values and duplicate records.
- Logged baseline salary statistics.

### Experiment 2 – Cleaned Analysis

- Removed 5 duplicate records.
- Converted 62 yearly salary values into monthly salaries.
- Replaced missing locality values with Unknown.
- Preserved missing salary values.

### Experiment 3 – Median Imputation

- Used the cleaned dataset.
- Imputed 335 missing salary values using the median salary of INR 18,500.
- Added a flag to identify imputed salary records.
- Logged imputation statistics.

## 7. Experiment Results

| Metric               | Baseline |  Cleaned |  Imputed |
| -------------------- | -------: | -------: | -------: |
| Total Records        |      835 |      830 |      830 |
| Duplicate Records    |        5 |        0 |        0 |
| Missing Salary       |      338 |      335 |        0 |
| Missing Locality     |      581 |        0 |        0 |
| Average Salary (INR) | 63087.60 | 22725.86 | 21020.24 |
| Median Salary (INR)  |    19250 |    18500 |    18500 |
| Missing Salary (%)   |    40.48 |    40.36 |     0.00 |

## 8. Key Findings

- Salary normalization substantially reduced the calculated average salary.
- Duplicate removal improved dataset consistency.
- Median imputation eliminated missing salary values.
- Approximately 40.36% of salary records were imputed.
- The cleaned dataset is preferable for reporting observed salary statistics, subject to further salary-period validation.

## 9. Generated Artifacts

- artifacts/experiment_comparison.csv
- artifacts/average_salary_comparison.png
- artifacts/missing_salary_comparison.png

All three artifacts were logged to the existing MLflow runs.

## 10. Evidence

### MLflow Experiment Comparison

![Experiment Comparison](evidence/01_compare.png)

### MLflow Run Details

![Run Details](evidence/02_details.png)

## 11. Validation Results

- Dataset loading: PASS
- ML
