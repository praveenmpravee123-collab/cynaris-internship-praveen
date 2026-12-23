# W9D5 – Tracked DA Experiment Pipeline

## 1. Project Overview

This project demonstrates an end-to-end customer churn prediction
pipeline using Python, Scikit-learn, and MLflow.

The pipeline integrates dataset generation, data validation,
exploratory data analysis, preprocessing, model training,
cross-validation, experiment tracking, model comparison,
model registration, prediction reproducibility, and automated testing.

## 2. Project Objectives

- Generate and validate a customer churn dataset.
- Perform exploratory data analysis and visualization.
- Build a reusable preprocessing pipeline.
- Train and compare three classification models.
- Track parameters, metrics, models, and artifacts using MLflow.
- Select the best model using cross-validation ROC-AUC.
- Register models with versioning and aliases.
- Verify registered model prediction reproducibility.
- Validate the complete pipeline through automated tests.

## 3. Technology Stack

| Technology       | Version                   |
| ---------------- | ------------------------- |
| Python           | 3.11.9                    |
| Pandas           | 2.3.3                     |
| NumPy            | 1.26.4                    |
| Scikit-learn     | 1.9.1                     |
| MLflow           | 3.18.0                    |
| Matplotlib       | Visualization             |
| Seaborn          | Statistical visualization |
| SQLite           | MLflow tracking backend   |
| Jupyter Notebook | Development environment   |
| Git and GitHub   | Version control           |

## 4. Dataset Overview

The project uses a synthetic customer churn dataset generated
for educational and experiment tracking purposes.

| Metric             |  Value |
| ------------------ | -----: |
| Total customers    |  5,000 |
| Total columns      |      9 |
| Input features     |      7 |
| Missing values     |      0 |
| Duplicate records  |      0 |
| Unique customers   |  5,000 |
| Retained customers |  2,854 |
| Churned customers  |  2,146 |
| Overall churn rate | 42.92% |

### Dataset Columns

- customer_id
- age
- tenure_months
- monthly_charges
- support_calls
- usage_hours
- contract_type
- payment_method
- churn

The customer ID and target variable were excluded from
the model input features.

## 5. Exploratory Data Analysis

Eight visualization files were generated across the EDA
and model evaluation stages.

### Key Business Insights

- Monthly contract customers have the highest churn rate at 52.73%.
- One-year contract customers have a churn rate of 38.69%.
- Two-year contract customers have a churn rate of 37.01%.
- Churned customers have an average tenure of 28.88 months.
- Retained customers have an average tenure of 41.49 months.
- Churned customers make more support calls on average.
- Churned customers have higher average monthly charges.
- Lower usage hours are associated with higher churn.

### Feature Correlation with Churn

| Feature         | Correlation |
| --------------- | ----------: |
| Support calls   |      0.2789 |
| Monthly charges |      0.1421 |
| Age             |     -0.0242 |
| Usage hours     |     -0.1718 |
| Tenure months   |     -0.3039 |

These findings describe associations within the synthetic dataset
and should not be interpreted as proven causal relationships.

## 6. Experiment Pipeline

The project follows the workflow below:

1. Environment verification
2. Synthetic dataset generation
3. Dataset validation
4. Exploratory data analysis
5. Data visualization
6. Feature preprocessing
7. Stratified train-test split
8. MLflow experiment configuration
9. Model training and cross-validation
10. Experiment tracking
11. Model comparison and selection
12. Final test evaluation
13. Model registration and versioning
14. Registered model prediction verification
15. End-to-end pipeline testing

## 7. Data Preprocessing

The preprocessing pipeline handles five numerical features
and two categorical features.

A stratified 80:20 train-test split was used to preserve
the target class distribution.

| Dataset          | Records |
| ---------------- | ------: |
| Training dataset |   4,000 |
| Testing dataset  |   1,000 |

All models were evaluated using five-fold stratified
cross-validation on the training dataset.

## 8. MLflow Experiment Tracking

Experiment Name:

`W9D5-Tracked-DA-Experiment-Pipeline`

Tracking URI:

`sqlite:///mlflow.db`

The following information was tracked:

- Model parameters
- Cross-validation metrics
- Training duration
- Model signatures
- Trained model pipelines
- Dataset artifacts
- EDA visualizations
- Evaluation charts
- Prediction reports
- Registry information
- Automated test results

Three successful model runs were recorded.
One earlier failed Random Forest serialization run was
retained as part of the experiment history.

## 9. Model Comparison

| Model               | CV Accuracy | CV Precision | CV Recall |  CV F1 | CV ROC-AUC |
| ------------------- | ----------: | -----------: | --------: | -----: | ---------: |
| Logistic Regression |      0.7132 |       0.6796 |    0.6261 | 0.6512 |     0.7875 |
| Gradient Boosting   |      0.7020 |       0.6656 |    0.6138 | 0.6385 |     0.7707 |
| Random Forest       |      0.6983 |       0.6623 |    0.6057 | 0.6326 |     0.7674 |

Logistic Regression was selected as the best model because
it achieved the highest cross-validation ROC-AUC.

It also recorded the shortest training duration among
the three evaluated models.

## 10. Final Model Evaluation

Best Model: Logistic Regression

| Evaluation Metric     |  Value |
| --------------------- | -----: |
| Test accuracy         | 71.40% |
| Test precision        | 69.92% |
| Test recall           | 58.51% |
| Test F1 score         | 0.6371 |
| Test ROC-AUC          | 0.7767 |
| Correct predictions   |    714 |
| Incorrect predictions |    286 |
| Total test records    |  1,000 |

### Confusion Matrix

| Actual / Predicted | Retained | Churned |
| ------------------ | -------: | ------: |
| Retained           |      463 |     108 |
| Churned            |      178 |     251 |

The model correctly identified 251 churned customers
but failed to identify 178 actual churn cases.

## 11. MLflow Model Registry

Registered Model Name:

`Customer_Churn_Prediction_Model`

| Version | Model               | Alias      | CV ROC-AUC | Status |
| ------- | ------------------- | ---------- | ---------: | ------ |
| 1       | Logistic Regression | Champion   |     0.7875 | READY  |
| 2       | Gradient Boosting   | Challenger |     0.7707 | READY  |
| 3       | Random Forest       | Candidate  |     0.7674 | READY  |

The Champion model can be loaded using:

```python
import mlflow.sklearn

model = mlflow.sklearn.load_model(
    "models:/Customer_Churn_Prediction_Model@Champion"
)
```

## 12. Prediction Reproducibility

The registered Champion model was reloaded and evaluated
against the original 1,000 test records.

| Validation                  | Result |
| --------------------------- | ------ |
| Registered model loading    | PASS   |
| Prediction reproducibility  | PASS   |
| Probability reproducibility | PASS   |
| Accuracy consistency        | PASS   |
| ROC-AUC consistency         | PASS   |
| Sample customer predictions | PASS   |

Original and reloaded model predictions matched exactly.

## 13. Sample Customer Predictions

| Customer   | Churn Probability | Risk Level |
| ---------- | ----------------: | ---------- |
| Customer 1 |            96.61% | High       |
| Customer 2 |             2.81% | Low        |
| Customer 3 |            64.05% | Medium     |
| Customer 4 |             7.53% | Low        |
| Customer 5 |            97.44% | High       |

The risk categories use illustrative probability thresholds
and have not been validated for real-world business decisions.

## 14. Automated Pipeline Testing

The complete pipeline was validated through 34 automated checks.

| Testing Metric | Result |
| -------------- | -----: |
| Total tests    |     34 |
| Passed         |     34 |
| Failed         |      0 |
| Success rate   |   100% |
| Overall status |   PASS |

Testing covered:

- Dataset integrity
- Feature validation
- Train-test split
- MLflow experiment tracking
- Model training
- Cross-validation metrics
- Model selection
- Final evaluation
- Model registry
- Alias verification
- Prediction reproducibility
- Chart and report generation
- MLflow artifact verification

The complete test report is available in `test_results.txt`.

## 15. Project Structure

```text
W9D5-Tracked-DA-Experiment-Pipeline/
|
|-- w9d5_tracked_da_experiment_pipeline.ipynb
|-- customer_churn_data.csv
|-- README.md
|-- test_results.txt
|
|-- charts/
|   |-- churn_distribution.png
|   |-- contract_churn_rate.png
|   |-- correlation_heatmap.png
|   |-- support_calls_churn.png
|   |-- tenure_vs_churn.png
|   |-- confusion_matrix.png
|   |-- roc_curve.png
|   |-- model_comparison.png
|
|-- reports/
|   |-- model_comparison.csv
|   |-- final_evaluation.json
|   |-- classification_report.txt
|   |-- test_predictions.csv
|   |-- model_registry_summary.csv
|   |-- sample_customer_predictions.csv
|
|-- evidence/
|   |-- W9D5_01_mlflow_experiment_runs.png
|   |-- W9D5_02_best_model_metrics.png
|   |-- W9D5_03_mlflow_artifacts.png
|   |-- W9D5_04_model_registry.png
|
|-- mlflow.db
|-- mlruns/
```

The MLflow database and artifact directories are generated
locally during notebook execution.

## 16. MLflow Evidence

### Experiment Runs

![Experiment Runs](evidence/W9D5_01_mlflow_experiment_runs.png)

### Best Model Metrics

![Best Model Metrics](evidence/W9D5_02_best_model_metrics.png)

### MLflow Artifacts

![MLflow Artifacts](evidence/W9D5_03_mlflow_artifacts.png)

### Model Registry

![Model Registry](evidence/W9D5_04_model_registry.png)

## 17. Execution Instructions

Install the required dependencies in a compatible Python
environment:

```bash
python -m pip install pandas==2.3.3 numpy==1.26.4 scikit-learn==1.9.1 mlflow==3.18.0 matplotlib seaborn jupyter
```

Open the project notebook:

```text
w9d5_tracked_da_experiment_pipeline.ipynb
```

Execute all notebook cells sequentially from the project
directory.

Start the MLflow UI:

```bash
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
```

Open the following URL:

http://127.0.0.1:5000

Navigate to the experiment and model registry to inspect
the recorded metrics, models, and artifacts.

## 18. Challenges and Solutions

### Visualization Compatibility

An unsupported Seaborn legend argument caused a
Matplotlib AttributeError.

The visualization code was adjusted to support the
installed library versions.

### Scikit-learn Compatibility

A Windows Application Control policy initially blocked
a Scikit-learn compiled module.

Model import and training compatibility checks were
performed before continuing successfully.

### MLflow Model Serialization

Tree-based models initially failed MLflow serialization
because Skops identified an untrusted tree object type.

The specific required tree type was explicitly trusted
for the locally trained models.

The successful Logistic Regression run was reused to
avoid unnecessary duplicate successful runs.

### MLflow Schema Warning

MLflow generated warnings regarding integer columns
and missing values during inference.

The current dataset contains no missing values.
Future inference pipelines should implement an explicit
missing-value and schema validation strategy.

## 19. Business Recommendations

- Prioritize retention campaigns for monthly contract customers.
- Improve support resolution for customers with frequent complaints.
- Monitor customers with declining service usage.
- Encourage suitable long-term subscription plans.
- Investigate pricing-related customer dissatisfaction.
- Use churn probability scores to prioritize retention outreach.

These recommendations are illustrative and require validation
using real customer data before business implementation.

## 20. Limitations

- The dataset is synthetic and may not represent actual customers.
- The model missed 178 churn cases in the test dataset.
- Risk thresholds are illustrative rather than business-validated.
- Prediction probabilities have not been independently calibrated.
- MLflow tracking was performed in a local environment.
- Production deployment and real-world monitoring were not performed.

## 21. Future Improvements

- Train and validate models using real customer data.
- Perform hyperparameter optimization.
- Improve churn recall through threshold optimization.
- Evaluate probability calibration.
- Implement automated experiment execution.
- Integrate CI/CD pipelines.
- Configure remote MLflow tracking.
- Implement production monitoring and data drift detection.

## 22. Conclusion

The Week 9 project successfully demonstrates a complete
tracked Data Analyst experiment pipeline using MLflow.

Three classification models were trained, evaluated,
compared, and registered with versioning and aliases.

Logistic Regression was selected as the Champion model,
achieving a test accuracy of 71.40% and ROC-AUC of 0.7767.

Registered model predictions were reproduced successfully,
and all 34 automated pipeline validation checks passed.

The project demonstrates local experiment tracking,
model lifecycle management, reproducibility, and
structured technical documentation.

## Author

Praveen Kumar M

Data Analyst Intern – 3 Month Programme

Cynaris Solutions Pvt. Ltd.

Week 9 – Day 5

December 4, 2026
