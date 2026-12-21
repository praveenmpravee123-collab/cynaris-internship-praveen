# W9D4 - MLflow Dashboard: Compare Model Versions

## Project Overview

This project compares three regression model configurations using MLflow experiment tracking and interactive dashboard visualizations.

## Objectives

- Train and evaluate multiple regression models.
- Track model parameters and performance metrics.
- Compare model runs using the MLflow dashboard.
- Identify the best-performing model based on RMSE.

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- MLflow 3.18.0
- SQLite

## Dataset

- Dataset: Scikit-learn Diabetes Dataset
- Total records: 442
- Features: 10
- Target column: 1
- Training samples: 353
- Testing samples: 89
- Missing values: 0
- Duplicate records: 0
- Random state: 42

## Model Performance

| Model                  |     MAE |       MSE |    RMSE |     R2 |
| ---------------------- | ------: | --------: | ------: | -----: |
| Linear Regression      | 42.7941 | 2900.1936 | 53.8534 | 0.4526 |
| Ridge Regression       | 46.1389 | 3077.4159 | 55.4745 | 0.4192 |
| Ridge Regression Tuned | 42.9969 | 2856.4869 | 53.4461 | 0.4609 |

## Best Model Selection

Ridge Regression with alpha=0.1 achieved the lowest RMSE and highest R2 score among the evaluated models.

Linear Regression achieved the lowest MAE.

The tuned Ridge model is recommended based on RMSE for this experiment. Further cross-validation is required before production deployment.

## MLflow Tracking

- Experiment: W9D4-Model-Comparison
- Tracking URI: sqlite:///mlflow.db
- Three model training runs
- One comparison analysis run
- Model parameters and evaluation metrics
- Trained model logging
- CSV report and visualization artifacts

## Dashboard Evidence

### Parallel Coordinates Plot

![Parallel Coordinates](evidence/01_mlflow_parallel_coordinates.png)

### Run Parameters

![Run Parameters](evidence/02_mlflow_run_parameters.png)

### Metrics Comparison

![Metrics Comparison](evidence/03_mlflow_metrics_comparison.png)

## Testing and Validation

- Total tests: 13
- Passed: 13
- Failed: 0
- Success rate: 100%

## Deliverables

- w9d4_model_comparison.ipynb
- model_comparison.csv
- charts/
- evidence/
- test_results.txt
- README.md

## How to Run

1. Open the Jupyter Notebook.
2. Execute all notebook cells.
3. Launch the MLflow dashboard using:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

4. Open http://127.0.0.1:5000
5. Select the experiment and compare the model runs.

## Future Improvements

- Perform cross-validation.
- Evaluate additional regression algorithms.
- Optimize hyperparameters using GridSearchCV.
- Compare model performance on unseen datasets.

## Conclusion

MLflow successfully enabled experiment tracking, model comparison, performance visualization and evidence-based model selection.
