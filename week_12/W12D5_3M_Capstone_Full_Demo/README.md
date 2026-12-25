
# W12D5 – 3-Month Capstone Full Demo

## AI Data Analyst Platform

![Status](https://img.shields.io/badge/Capstone-PASS-success)
![Live Tests](https://img.shields.io/badge/Live_Tests-206%2F206-success)
![Historical Tests](https://img.shields.io/badge/Historical-172%2F172-blue)
![Python](https://img.shields.io/badge/Python-3.14.4-blue)
![Deployment](https://img.shields.io/badge/Deployment-Local-orange)

---

## 1. Project Information

| Field | Details |
|---|---|
| Intern | Praveen Kumar M. |
| Organisation | Cynaris Solutions Pvt. Ltd. |
| Role | Data Analyst Intern |
| Programme | 3-Month Programme |
| Week | Week 12 |
| Day | Day 5 |
| Task | 3-Month Capstone Full Demo |
| Date | 25 December 2026 |
| Environment | WSL Ubuntu |
| Final Status | PASS |

---

## 2. Executive Summary

This project demonstrates the final implementation and validation of a local AI-powered data analytics platform.

The capstone combines data quality validation, SQL analytics, performance benchmarking, query caching, machine learning, local language model integration, security controls, FastAPI testing and executive reporting.

Historical evidence from previous Week 12 activities was reconciled separately from fresh live demonstration tests.

### Final Results

| Metric | Result |
|---|---:|
| Historical Validation | 172/172 |
| Fresh Live Validation | 206/206 |
| Live Modules | 7/7 |
| Live Pass Rate | 100% |
| Failed Live Tests | 0 |
| Validated Output Exports | 30/30 |
| PDF Correction Checks | 12/12 |
| PDF Visual Review | 10/10 pages |
| Total Output Files | 32 |
| Final Status | PASS |

---

## 3. Project Objectives

- Reconcile previous capstone validation evidence.
- Demonstrate an end-to-end analytics workflow.
- Generate and validate a synthetic sales dataset.
- Implement DuckDB SQL analytics.
- Compare Pandas and DuckDB query performance.
- Demonstrate query caching.
- Train and evaluate profit prediction models.
- Integrate a free local language model.
- Validate selected security controls.
- Test FastAPI analytics endpoints.
- Generate executive dashboards and professional documentation.

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Environment | WSL Ubuntu |
| Notebook | Jupyter Notebook |
| Data Processing | Pandas, NumPy |
| Database | DuckDB |
| Database Toolkit | SQLAlchemy |
| Visualisation | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Local AI | Ollama |
| Language Model | Qwen 2.5 3B |
| API Framework | FastAPI |
| Request Validation | Pydantic |
| API Testing | HTTPX, TestClient |
| Authentication | PBKDF2-HMAC-SHA256 |
| PDF Generation | ReportLab |
| PDF Validation | PyPDF |
| Version Control | Git and GitHub |

---

## 5. Platform Architecture

```mermaid
flowchart TD
    A[Synthetic Sales Data] --> B[Data Quality Validation]
    B --> C[DuckDB SQL Analytics]
    C --> D[Performance Benchmarking]
    D --> E[Query Caching]
    C --> F[ML Profit Prediction]
    C --> G[Local AI Analytics]
    C --> H[FastAPI Analytics]
    I[Security Control Validation] --> J[Consolidated Validation]
    E --> J
    F --> J
    G --> J
    H --> J
    J --> K[Executive Dashboard]
    K --> L[CSV and PNG Exports]
    L --> M[Final PDF Report]
```

The architecture represents the local notebook demonstration workflow. Machine learning and language model inference are validated separately from the FastAPI analytics endpoints.

---

## 6. Historical Evidence Reconciliation

Previous Week 12 activities were consolidated and reviewed.

| Activity | Passed | Total | Status |
|---|---:|---:|---|
| W12D1 – Production Architecture Review | 52 | 52 | PASS |
| W12D2 – Performance Optimisation | 13 | 13 | PASS |
| W12D3 – Security Audit | 107 | 107 | PASS |
| **Total** | **172** | **172** | **PASS** |

W12D4 documentation and demonstration preparation evidence was also reviewed.

Historical evidence represents previously completed validation records and is not counted as fresh test execution.

---

## 7. Fresh Live Validation

| Module | Total Tests | Passed | Failed | Status |
|---|---:|---:|---:|---|
| Data Quality | 20 | 20 | 0 | PASS |
| Database and SQL Analytics | 24 | 24 | 0 | PASS |
| Performance and Query Caching | 23 | 23 | 0 | PASS |
| Machine Learning | 26 | 26 | 0 | PASS |
| Local AI Analytics | 21 | 21 | 0 | PASS |
| Security | 43 | 43 | 0 | PASS |
| API Integration | 49 | 49 | 0 | PASS |
| **Total** | **206** | **206** | **0** | **PASS** |

All seven live modules were reconciled against their expected validation counts.

---

## 8. Dataset Overview

A reproducible synthetic sales dataset was generated for the capstone demonstration.

| Attribute | Details |
|---|---|
| Dataset Type | Synthetic Sales |
| Records | 100,000 |
| Columns | 13 |
| Random Seed | 42 |
| Reporting Period | January–December 2025 |
| Regions | 5 |
| Product Categories | 5 |
| Sales Channels | 3 |
| Data Quality Tests | 20/20 PASS |

### Dataset Columns

- order_id
- order_date
- region
- category
- sales_channel
- quantity
- unit_price
- discount
- revenue
- total_cost
- profit
- month
- profit_margin_pct

The raw synthetic dataset is generated within the notebook and is not included as a separate CSV export.

---

## 9. Business Analytics and KPIs

| Business KPI | Value |
|---|---:|
| Total Orders | 100,000 |
| Total Revenue | INR 2,491,657,489.23 |
| Total Cost | INR 1,673,875,785.53 |
| Total Profit | INR 817,781,703.70 |
| Total Units Sold | 1,052,417 |
| Profit Margin | 32.82% |
| Average Order Value | INR 24,916.57 |

### Key Business Insights

- South recorded the highest regional revenue of INR 502,169,664.29.
- Electronics recorded the highest category profit of INR 164,727,830.23.
- January 2025 recorded the highest monthly revenue of INR 215,768,874.43.
- The overall synthetic profit margin was 32.82%.

All financial figures are derived from synthetic data and do not represent actual company financial performance.

---

## 10. Database and SQL Analytics

DuckDB was used to demonstrate local analytical database operations.

### Implemented Operations

- In-memory database creation.
- Sales table ingestion.
- Record count validation.
- Financial KPI aggregation.
- Regional revenue analysis.
- Category performance analysis.
- Sales channel analysis.
- Monthly revenue analysis.
- Independent Pandas and SQL reconciliation.

### Validation Results

| Metric | Result |
|---|---|
| Database Records | 100,000 |
| Database Columns | 13 |
| KPI Reconciliation | 7/7 |
| Database Validation | 24/24 PASS |

---

## 11. Performance Optimisation

### Fresh Benchmark Results

| Query | DuckDB (ms) | Pandas (ms) |
|---|---:|---:|
| Regional Aggregation | 4.787 | 3.828 |
| Category Aggregation | 5.372 | 3.259 |
| Monthly Aggregation | 5.398 | 4.316 |

### Historical vs Fresh Performance

| Metric | Result |
|---|---:|
| Historical DuckDB Average Speedup | 2.61x |
| Fresh DuckDB Average Speedup | 0.74x |

Pandas outperformed DuckDB in the three fresh benchmark queries. Performance results depend on the dataset, query complexity, execution environment and workload.

### Query Caching Results

| Metric | Result |
|---|---:|
| Total Requests | 55 |
| Cache Hits | 50 |
| Cache Misses | 5 |
| Cache Hit Rate | 90.91% |
| Average Cache Speedup | 305.54x |
| Maximum Observed Cache Speedup | 463.22x |
| Performance Validation | 23/23 PASS |

Caching was evaluated against an unchanged dataset. Production implementation requires cache invalidation and concurrency controls.

---

## 12. Machine Learning

### Objective

Predict order-level profit using synthetic sales features.

### Model Configuration

| Attribute | Details |
|---|---|
| Target Variable | profit |
| Training Records | 80,000 |
| Testing Records | 20,000 |
| Train-Test Split | 80:20 |
| Random Seed | 42 |
| Best Model | Random Forest |

### Evaluated Models

| Model | RMSE | R-Squared |
|---|---:|---:|
| Baseline | 7,587.05 | — |
| Linear Regression | 3,773.48 | 0.7526 |
| Random Forest | 2,573.97 | 0.8849 |

### Best Model Results

| Metric | Result |
|---|---:|
| RMSE | 2,573.97 |
| MAE | 1,702.35 |
| R-Squared | 0.8849 |
| RMSE Improvement vs Baseline | 66.07% |
| ML Validation | 26/26 PASS |

### Leading Features

| Feature | Relative Importance |
|---|---:|
| Quantity | 47.3475% |
| Unit Price | 43.0196% |
| Discount | 7.8757% |

### Machine Learning Dashboard

![Machine Learning Dashboard](outputs/machine_learning_dashboard.png)

The dashboard presents model comparison, actual versus predicted profit, feature importance and residual distribution.

Model selection and evaluation use a random holdout split of synthetic data. Further independent validation is required before operational use.

---

## 13. Local AI Analytics

The platform integrates Ollama with a locally hosted Qwen 2.5 3B language model.

No paid external language model API is required.

### AI Analytics Workflow

1. Receive a natural language business question.
2. Classify the question into an approved business intent.
3. Select a predefined read-only SQL template.
4. Execute the approved SQL query.
5. Reconcile results against independent Pandas calculations.
6. Generate a deterministic business insight from verified results.

### AI Validation Results

| Metric | Result |
|---|---|
| Provider | Ollama |
| Model | qwen2.5:3b |
| Deployment | Local |
| Business Questions Passed | 7/7 |
| Unsafe Requests Classified | 3/3 |
| Average Inference Time | 2.019 seconds |
| AI Validation | 21/21 PASS |

The language model performs intent classification rather than unrestricted SQL generation.

Unsupported requests are prevented from reaching the approved SQL execution workflow.

---

## 14. Security Validation

Selected security controls were implemented and tested within the local demonstration.

### Security Controls

| Control | Tests | Passed | Status |
|---|---:|---:|---|
| Authentication | 7 | 7 | PASS |
| Role-Based Access Control | 14 | 14 | PASS |
| SQL Security | 6 | 6 | PASS |
| Data Masking | 6 | 6 | PASS |
| Audit Logging | 6 | 6 | PASS |
| Database Integrity | 4 | 4 | PASS |
| **Total** | **43** | **43** | **PASS** |

### Authentication Configuration

- Password hashing: PBKDF2-HMAC-SHA256.
- Iterations: 600,000.
- Random salt length: 32 bytes.
- Derived hash length: 32 bytes.

### Additional Controls

- Application-level role-based access control.
- Parameterised SQL queries.
- Synthetic sensitive data masking.
- In-memory audit logging.
- Aggregate database integrity validation.
- Temporary demonstration API authentication.

Temporary credentials, password hashes, salts and API keys are not included in the generated output exports.

The security tests demonstrate selected controls and do not constitute a comprehensive production security certification.

---

## 15. FastAPI Integration

FastAPI was used to demonstrate local HTTP analytics endpoints.

### Endpoint Registry

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Health check |
| GET | /kpis | Business KPI summary |
| GET | /analytics/regions | Regional analytics |
| GET | /analytics/categories | Category analytics |
| GET | /analytics/monthly | Monthly analytics |
| POST | /analytics/query | Approved analytics query |
| POST | /analytics/region | Region-specific analytics |

### API Validation Results

| Metric | Result |
|---|---:|
| Registered Endpoints | 7 |
| HTTP Requests | 23 |
| Validation Tests | 49 |
| Passed Tests | 49 |
| Failed Tests | 0 |
| Average Response Time | 22.537 ms |
| Overall Status | PASS |

### HTTP Status Validation

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 401 | Unauthorised request |
| 404 | Resource not found |
| 405 | Method not allowed |
| 422 | Request validation error |

API testing was performed locally using FastAPI TestClient. Response times exclude real network latency.

The endpoints use prepared analytics snapshots. ML and LLM inference are not exposed as model-serving API endpoints.

---

## 16. Executive Dashboard

![Final Executive Dashboard](outputs/final_executive_dashboard.png)

The executive dashboard presents:

- Fresh live module validation.
- Historical versus fresh live validation.
- Synthetic sales financial performance.
- Monthly revenue trends for 2025.
- Final capstone demonstration status.

---

## 17. Output Deliverables

| Deliverable Category | Files |
|---|---:|
| Consolidated Validation | 5 |
| Business Analytics | 3 |
| Machine Learning | 3 |
| Local AI Analytics | 4 |
| Security Validation | 7 |
| FastAPI Validation | 5 |
| Executive Summary | 1 |
| Dashboard Images | 2 |
| Export Inventory | 1 |
| Final PDF Report | 1 |
| **Total Output Files** | **32** |

### Consolidated Validation

- [Live Validation Results](outputs/live_validation_results.csv)
- [Live Module Scorecard](outputs/live_module_scorecard.csv)
- [Live Module Reconciliation](outputs/live_module_reconciliation.csv)
- [Final Consolidated Scorecard](outputs/final_consolidated_scorecard.csv)
- [Executive Business KPIs](outputs/executive_business_kpis.csv)

### Business Analytics

- [Regional Sales Summary](outputs/sales_region_summary.csv)
- [Category Sales Summary](outputs/sales_category_summary.csv)
- [Monthly Sales Summary](outputs/sales_monthly_summary.csv)

### Machine Learning

- [Model Metrics](outputs/ml_model_metrics.csv)
- [Sample Predictions](outputs/ml_sample_predictions.csv)
- [Feature Importance](outputs/ml_feature_importance.csv)

### Local AI Analytics

- [Business Question Results](outputs/ai_business_question_results.csv)
- [AI Safety Results](outputs/ai_safety_results.csv)
- [AI Validation Results](outputs/ai_validation_results.csv)
- [AI Summary](outputs/ai_summary.csv)

### Security Validation

- [Security Validation Results](outputs/security_validation_results.csv)
- [Security Control Scorecard](outputs/security_control_scorecard.csv)
- [RBAC Results](outputs/security_rbac_results.csv)
- [SQL Injection Results](outputs/security_sql_injection_results.csv)
- [Masked Data](outputs/security_masked_data.csv)
- [Audit Logs](outputs/security_audit_logs.csv)
- [Security Summary](outputs/security_summary.csv)

### FastAPI Validation

- [API Endpoint Registry](outputs/api_endpoint_registry.csv)
- [API Response Inventory](outputs/api_response_inventory.csv)
- [API Query Results](outputs/api_query_results.csv)
- [API Validation Results](outputs/api_validation_results.csv)
- [API Summary](outputs/api_summary.csv)

### Executive Deliverables

- [Final Executive Summary](outputs/final_executive_summary.csv)
- [Executive Dashboard](outputs/final_executive_dashboard.png)
- [Machine Learning Dashboard](outputs/machine_learning_dashboard.png)
- [Final Export Inventory](outputs/final_export_inventory.csv)
- [Final Capstone PDF Report](outputs/W12D5_Final_Capstone_Demo_Report.pdf)

---

## 18. Final PDF Report

**Filename:** W12D5_Final_Capstone_Demo_Report.pdf

| Attribute | Result |
|---|---|
| PDF Engine | ReportLab |
| Page Size | A4 |
| Total Pages | 10 |
| File Size | 764.45 KB |
| PDF Header | VALID |
| PDF Parser | PASS |
| Correction Validation | 12/12 PASS |
| Visual Review | 10/10 pages |
| Final Status | PASS |

### Report Contents

1. Cover and Executive Summary.
2. Platform Architecture.
3. Consolidated Validation Results.
4. Business Analytics and KPIs.
5. Performance and Machine Learning.
6. Local AI and Security.
7. FastAPI Integration.
8. Executive Dashboard.
9. Machine Learning Dashboard.
10. Deliverables, Limitations and Conclusion.

### Download Report

[View Final Capstone Demo Report](outputs/W12D5_Final_Capstone_Demo_Report.pdf)

---

## 19. Execution Environment

| Package | Version |
|---|---|
| Python | 3.14.4 |
| Pandas | 3.1.2 |
| NumPy | 2.5.5 |
| Matplotlib | 3.11.2 |
| Seaborn | 0.13.2 |
| Scikit-learn | 1.9.1 |
| DuckDB | 2.0.1 |
| SQLAlchemy | 2.1.10 |
| FastAPI | 0.168.3 |
| Pydantic | 2.14.4 |
| HTTPX | 0.29.0 |
| MLflow | 3.18.2 |
| Joblib | 1.6.0 |
| ReportLab | 5.2.0 |
| PyPDF | 7.4.2 |

---

## 20. Execution Instructions

### Prerequisites

- WSL Ubuntu.
- Python virtual environment.
- Jupyter Notebook.
- Required Python dependencies.
- Ollama running locally.
- Qwen 2.5 3B model available.
- Previous Week 12 deliverables available in the repository.
- Existing outputs directory.

### Activate Environment

```bash
source /home/prave/.prophet_env/bin/activate
```

The environment path above reflects the original demonstration machine and should be adjusted for other systems.

### Install PDF Dependencies

```bash
python -m pip install reportlab pypdf
```

### Verify Local Language Model

```bash
ollama list
```

### Execution Workflow

1. Open the W12D5 Jupyter Notebook.
2. Select the appropriate Python environment.
3. Verify that previous Week 12 deliverables are available.
4. Ensure the local Ollama service is running.
5. Execute notebook cells sequentially.
6. Generate the consolidated validation dashboard.
7. Export CSV and PNG deliverables.
8. Generate the initial PDF report.
9. Execute the final PDF correction and validation cell.
10. Review the generated output files.

The final PDF correction cell depends on the original PDF generation cell being executed within the same notebook kernel session.

---

## 21. Validation Methodology

The capstone uses multiple validation layers:

- Environment dependency checks.
- Historical evidence reconciliation.
- Synthetic dataset quality checks.
- Pandas and SQL result reconciliation.
- Performance benchmark validation.
- Cache hit and miss verification.
- Machine learning metric validation.
- Local AI intent and safety checks.
- Security control testing.
- HTTP request and response validation.
- Consolidated module reconciliation.
- CSV structure and dimension validation.
- PNG file signature validation.
- PDF parsing and content verification.
- Final PDF visual inspection.

---

## 22. Limitations

- Historical evidence is not fresh test execution.
- Financial analytics use synthetic data.
- Performance benchmarks are workload-specific.
- Cache results apply to an unchanged dataset.
- Machine learning evaluation uses a random holdout split.
- Model selection requires further independent validation.
- Local AI supports predefined business intents only.
- Security validation covers selected local controls.
- Audit logs are stored in memory.
- FastAPI testing uses a local TestClient.
- ML and LLM inference are not integrated into API model-serving endpoints.
- Public production deployment has not been performed.
- Production TLS, rate limiting and integrated RBAC require further implementation.
- Passing demonstration tests does not certify production readiness.

---

## 23. Future Enhancements

- Integrate real-world business datasets.
- Implement persistent database storage.
- Introduce production cache invalidation.
- Add independent ML validation and monitoring.
- Implement model-serving API endpoints.
- Expand local AI intent coverage.
- Introduce persistent audit logging.
- Integrate production-grade authentication and authorisation.
- Implement API rate limiting and TLS.
- Add automated CI/CD validation.
- Perform deployment and scalability testing.

---

## 24. Final Conclusion

The AI Data Analyst Platform capstone successfully demonstrates a local end-to-end analytics workflow combining data processing, SQL analytics, performance optimisation, machine learning, local AI, security validation, API testing and executive reporting.

All seven live modules completed their expected validation checks.

Historical evidence and fresh live validation results were maintained separately for transparent reporting.

The final deliverables include structured CSV evidence, executive dashboards, machine learning visualisations and a validated professional PDF report.

| Final Metric | Result |
|---|---|
| Historical Evidence | 172/172 PASS |
| Fresh Live Validation | 206/206 PASS |
| Live Module Reconciliation | 7/7 PASS |
| Output Export Validation | 30/30 PASS |
| PDF Correction Validation | 12/12 PASS |
| PDF Visual Review | 10/10 PASS |
| Final Demonstration Status | PASS |

---

## 25. Author

**Praveen Kumar M.**

Data Analyst Intern  
Cynaris Solutions Pvt. Ltd.  
3-Month Programme

**Project:** AI Data Analyst Platform  
**Milestone:** W12D5 – Capstone Full Demo  
**Date:** 25 December 2026

---

**Final Capstone Demonstration Status: PASS**
