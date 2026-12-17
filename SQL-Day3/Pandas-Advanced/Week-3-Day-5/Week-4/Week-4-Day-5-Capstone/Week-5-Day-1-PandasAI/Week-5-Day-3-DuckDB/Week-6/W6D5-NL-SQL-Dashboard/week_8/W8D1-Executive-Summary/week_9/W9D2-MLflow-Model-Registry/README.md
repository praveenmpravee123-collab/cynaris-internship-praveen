# W9D2 – MLflow Model Registry

## Project Overview

This project demonstrates model registration, versioning, performance comparison, alias management, and model validation using MLflow Model Registry.

## Objectives

- Train multiple regression models.
- Track model parameters and evaluation metrics.
- Register models in MLflow Model Registry.
- Manage model versions.
- Assign Champion and Challenger aliases.
- Load registered models and validate predictions.
- Verify registered models through the MLflow UI.

## Technologies Used

- Python 3.11.9
- Jupyter Notebook
- MLflow 3.18.0
- Pandas
- NumPy
- Scikit-learn
- SQLite

## Dataset

Scikit-learn Diabetes Dataset

| Attribute        | Value |
| ---------------- | ----: |
| Total samples    |   442 |
| Input features   |    10 |
| Training samples |   353 |
| Testing samples  |    89 |

## Model Performance

| Metric   | Linear Regression | Ridge Regression |
| -------- | ----------------: | ---------------: |
| MAE      |           41.8144 |          42.0061 |
| MSE      |         2594.6297 |        2654.1005 |
| RMSE     |           50.9375 |          51.5180 |
| R2 Score |            0.5927 |           0.5834 |

Linear Regression achieved better performance on the test dataset and was selected as the Champion model.

## Model Registry

Registered Model: `Analyst_Regression_Model`

| Version   | Algorithm                    | Alias      |
| --------- | ---------------------------- | ---------- |
| Version 1 | Linear Regression            | champion   |
| Version 2 | Ridge Regression (alpha=0.1) | challenger |

## Implementation Workflow

1. Configure MLflow tracking and registry.
2. Load and prepare the dataset.
3. Train Linear and Ridge Regression models.
4. Evaluate model performance.
5. Create MLflow Python model wrappers.
6. Log model parameters and metrics.
7. Register both model versions.
8. Assign Champion and Challenger aliases.
9. Load registered models using aliases.
10. Validate predictions.
11. Verify model versions and metrics through the MLflow UI.

## Validation Results

- Dataset preparation: PASSED
- Model training: PASSED
- Model evaluation: PASSED
- Model registration: PASSED
- Model versioning: PASSED
- Alias assignment: PASSED
- Champion prediction validation: PASSED
- Challenger prediction validation: PASSED
- MLflow UI verification: PASSED

## How to Run

1. Activate the Python virtual environment.
2. Open `w9d2_mlflow_model_registry.ipynb`.
3. Execute the notebook cells sequentially.
4. Open a
