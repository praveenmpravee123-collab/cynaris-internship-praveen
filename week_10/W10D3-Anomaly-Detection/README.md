# W10D3 – Anomaly Detection

## Project Overview

This project demonstrates sales anomaly detection using statistical methods and an unsupervised machine learning algorithm to identify unusual sales spikes and drops.

## Objectives

- Generate and validate a synthetic sales dataset.
- Perform exploratory data analysis.
- Detect anomalies using Z-Score, IQR, and Isolation Forest.
- Compare detection methods using evaluation metrics.
- Export analytical results and visualization evidence.

## Dataset Summary

| Parameter | Value |
|---|---|
| Dataset Type | Synthetic Daily Sales |
| Date Range | Jan 2025 – Dec 2025 |
| Total Records | 365 |
| Normal Records | 345 |
| Injected Anomalies | 20 |
| Anomaly Percentage | 5.48% |
| Data Quality Score | 100% |

## Technologies Used

- Python 3.14.4
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- VS Code
- Ubuntu WSL

## Methodology

### 1. Z-Score

Identifies anomalies using an absolute Z-Score threshold of 3.

### 2. Interquartile Range (IQR)

Detects outliers using quartile-based boundaries.

- Lower Bound: 6809.64
- Upper Bound: 13138.28

### 3. Isolation Forest

An unsupervised machine learning algorithm that isolates unusual observations.

- Number of Trees: 200
- Contamination: 0.055
- Random State: 42
- Input Feature: Sales

## Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Z-Score | 98.63% | 100.00% | 75.00% | 85.71% |
| IQR | 99.45% | 90.91% | 100.00% | 95.24% |
| Isolation Forest | 99.73% | 95.24% | 100.00% | 97.56% |

## Detection Summary

| Model | Detected | True Positives | False Positives | Missed |
|---|---:|---:|---:|---:|
| Z-Score | 15 | 15 | 0 | 5 |
| IQR | 22 | 20 | 2 | 0 |
| Isolation Forest | 21 | 20 | 1 | 0 |

## Best Performing Model

Isolation Forest achieved the highest F1-Score of 97.56%, successfully detecting all 20 injected anomalies with only one false positive.

## Project Structure

```text
W10D3-Anomaly-Detection/
├── data/
│   ├── daily_sales.csv
│   ├── anomaly_detection_results.csv
│   ├── model_comparison.csv
│   └── detected_anomalies.csv
├── evidence/
│   ├── 01_eda.png
│   ├── 02_anomaly_detection.png
│   ├── 03_confusion_matrix.png
│   └── 04_model_performance.png
├── anomaly_detection.ipynb
└── README.md
```

## Visualization Evidence

### Exploratory Data Analysis

![EDA](evidence/01_eda.png)

### Anomaly Detection Comparison

![Anomaly Detection](evidence/02_anomaly_detection.png)

### Confusion Matrix Comparison

![Confusion Matrix](evidence/03_confusion_matrix.png)

### Model Performance Comparison

![Model Performance](evidence/04_model_performance.png)

## How to Run

1. Open the project folder in VS Code using Ubuntu WSL.
2. Select a Python kernel with the required libraries installed.
3. Open anomaly_detection.ipynb.
4. Run all notebook cells sequentially.
5. Review the generated CSV files and visualization evidence.

## Challenges and Solutions

- Windows Application Control blocked a Scikit-learn DLL. Resolved by using the Ubuntu WSL Python environment.
- Missing Python packages were installed in the selected notebook environment.
- Blank visualization exports were resolved by saving the correct Matplotlib figure objects before displaying them.

## Limitations

- The dataset is synthetic and contains intentionally injected anomalies.
- Isolation Forest contamination was selected using the known synthetic anomaly proportion.
- Models were evaluated on the same dataset used for fitting or calculating thresholds.
- Results do not represent independent test performance.
- Seasonal and contextual anomalies were not considered.

## Future Improvements

- Evaluate models using real-world sales datasets.
- Implement rolling statistical thresholds.
- Include seasonal and multivariate anomaly detection.
- Validate performance on unseen data.
- Develop an interactive anomaly monitoring dashboard.

## Conclusion

Isolation Forest provided the best balance between precision and recall on the synthetic dataset. Statistical methods also demonstrated effective anomaly detection with simpler implementation.

## Author

Praveen Kumar M

Data Analyst Intern – Cynaris Solutions Pvt. Ltd.

Week 10 – Day 3 | December 2026
