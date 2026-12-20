# MEESHO – SUPPLY CHAIN ANALYTICS

## Final Business Report and Recommendations

**Prepared by:** Praveen Kumar M  
**Role:** Data Analyst Intern  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Project:** Supplier Performance Analytics  
**Reporting Period:** April 2025 – September 2026  
**Milestone:** Week 10  
**Date:** 20 December 2026

---

## 1. Executive Summary

This project evaluates supplier delivery performance, product quality, operational reliability, and supply chain efficiency using 110 purchase orders across ten suppliers and five product categories over an 18-month reporting period.

### Key Performance Indicators

| Business KPI                     |    Actual Performance |
| -------------------------------- | --------------------: |
| Total Purchase Orders            |                   110 |
| Total Suppliers                  |                    10 |
| OTIF Rate                        |                70.00% |
| OTIF Target                      |                85.00% |
| OTIF Performance Gap             | -15 percentage points |
| Average Defect Rate              |                 0.56% |
| Average Lead Time                |             1.89 days |
| Average Signed Delivery Variance |             0.34 days |
| Failed OTIF Orders               |                    33 |

### Key Business Findings

- Six of ten suppliers perform below the 85% OTIF target.
- Tier C suppliers account for 29 of the 33 OTIF failures.
- Home & Kitchen records the lowest category OTIF rate at 50%.
- Delayed deliveries demonstrate a significant association with product defects.
- Anomaly detection identifies eleven consensus-priority purchase orders requiring investigation.
- Supplier S003 contributes six of these eleven priority orders.

### Strategic Recommendations

1. Implement corrective action plans for underperforming suppliers.
2. Investigate high-priority delivery and quality anomalies.
3. Establish regular KPI monitoring and strengthen data governance.

### Expected Business Value

The proposed actions aim to improve supplier accountability, reduce delivery failures, strengthen quality monitoring, and enable evidence-based procurement decisions.

Actual financial savings and future performance improvements require operational implementation and subsequent measurement.

<div style="page-break-after: always;"></div>

## 2. Business Context and Project Objectives

### 2.1 Business Context

Reliable supplier performance is essential for maintaining product availability, customer satisfaction, and operational efficiency within an e-commerce supply chain.

Delivery delays, incomplete order fulfilment, product defects, and inconsistent supplier performance can disrupt inventory planning and increase operational risk.

This project provides a structured analytical framework for identifying these issues and supporting supplier management decisions.

### 2.2 Project Objectives

- Measure supplier performance using standardized KPIs.
- Identify suppliers operating below expected service levels.
- Analyse delivery, quality, and fulfilment patterns.
- Identify high-risk product categories.
- Detect unusual historical purchase order behaviour.
- Develop interactive business intelligence dashboards.
- Provide actionable business recommendations.
- Establish a reproducible analytical reporting process.

## 3. Data Sources and Scope

Three datasets were provided for the analysis.

| Dataset                  | Records | Columns | Purpose                                |
| ------------------------ | ------: | ------: | -------------------------------------- |
| da_bus_routes (1).csv    |      20 |       8 | Supplier route information             |
| da_journey_records.csv   |     110 |      17 | Transactional purchase order records   |
| da_ridership_summary.csv |      90 |      12 | Monthly supplier performance summaries |

### 3.1 Analytical Coverage

- Reporting period: April 2025 to September 2026.
- Transactional purchase orders: 110.
- Unique suppliers: 10.
- Product categories: 5.
- Reporting months: 18.
- Supplier routes: 20.

The transactional purchase order dataset is used as the primary source for operational KPIs.

The monthly summary dataset is assessed separately because its supplier coverage and aggregation values do not fully reconcile with the transactional records.

## 4. Analysis Methodology

### 4.1 Analytical Workflow

The project follows a structured analytical process:

1. Data ingestion and source inventory.
2. Data profiling and quality assessment.
3. Data cleaning and transformation.
4. KPI calculation.
5. Exploratory data analysis.
6. Supplier segmentation.
7. Statistical hypothesis testing.
8. Cross-source and cross-method validation.
9. Dashboard development.
10. Anomaly detection.
11. Business recommendations and reporting.

### 4.2 Tools and Technologies

| Technology       | Application                               |
| ---------------- | ----------------------------------------- |
| Python           | Data processing and analytical workflows  |
| Pandas           | Data transformation and aggregation       |
| NumPy            | Numerical calculations                    |
| Matplotlib       | Business visualizations                   |
| SciPy            | Statistical hypothesis testing            |
| Scikit-learn     | Isolation Forest anomaly detection        |
| SQLite           | Independent calculation-method validation |
| Power BI         | Interactive dashboards                    |
| DAX              | Dynamic business KPI calculations         |
| Jupyter Notebook | Reproducible analytical documentation     |
| Git              | Local analytical version control          |
| Pandoc           | Business report conversion                |

### 4.3 Data Quality Assessment

The three source datasets were evaluated for:

- Missing values.
- Duplicate records.
- Data type consistency.
- Supplier and route relationships.
- Purchase order uniqueness.
- Date consistency.
- Quantity validity.
- KPI calculation consistency.
- Cross-source supplier coverage.

Two stored lead-time values were inconsistent with the corresponding order and delivery dates.

Corrected lead time was calculated directly from the source dates without modifying the original source files.

### 4.4 KPI Definitions

| KPI                 | Calculation                                                         |
| ------------------- | ------------------------------------------------------------------- |
| Total Orders        | Count of unique purchase orders                                     |
| OTIF Rate           | Successful OTIF orders divided by total orders, multiplied by 100   |
| Average Defect Rate | Arithmetic mean of order-level defect percentages                   |
| Lead Time           | Actual delivery date minus order date                               |
| Delivery Variance   | Actual delivery date minus committed delivery date                  |
| Failed OTIF Orders  | Orders failing the on-time or in-full condition                     |
| Shortfall Rate      | Undelivered quantity divided by ordered quantity, multiplied by 100 |

An order qualifies as OTIF when it is delivered on or before the committed delivery date and the delivered quantity meets or exceeds the ordered quantity.

Delivery variance is signed:

- Negative values indicate early delivery.
- Zero indicates delivery on the committed date.
- Positive values indicate delayed delivery.

Average defect rate is an order-level arithmetic mean and should not be interpreted as a quantity-weighted enterprise defect rate.

### 4.5 Supplier Segmentation Framework

| Tier | OTIF Threshold   | Business Interpretation          |
| ---- | ---------------- | -------------------------------- |
| A    | 85% or above     | Meets target                     |
| B    | 70% to below 85% | Requires improvement             |
| C    | Below 70%        | High-priority performance review |

The segmentation thresholds are analytical rules established for this project.

Suppliers with fewer than ten purchase orders are flagged as limited-sample suppliers.

### 4.6 Statistical Analysis

Fisher's exact test was used to examine the association between delivery delays and the occurrence of product defects.

A significance threshold of 0.05 was applied.

The test evaluates statistical association and does not establish causation.

### 4.7 Anomaly Detection Methodology

Three complementary methods were implemented:

**Interquartile Range (IQR)**

Identifies observations outside the conventional 1.5-IQR boundaries.

**Z-Score**

Identifies observations with an absolute standardized score greater than three.

**Isolation Forest**

Identifies unusual multivariate observations using 200 estimators, an exploratory contamination setting of 10%, and a fixed random state of 42.

Four analytical features were used:

- Corrected lead time.
- Signed delivery variance.
- Defect rate.
- Quantity shortfall rate.

Investigation priority is determined by agreement between methods.

| Priority    | Number of Methods Flagging the Order |
| ----------- | -----------------------------------: |
| High        |                                    3 |
| Medium      |                                    2 |
| Low         |                                    1 |
| Not Flagged |                                    0 |

These priorities represent analytical agreement rather than confirmed operational severity or model accuracy.

## 5. Overall Supply Chain Performance

| Metric                           |    Result |
| -------------------------------- | --------: |
| Total Orders                     |       110 |
| Successful OTIF Orders           |        77 |
| Failed OTIF Orders               |        33 |
| OTIF Rate                        |    70.00% |
| OTIF Target                      |    85.00% |
| Average Defect Rate              |     0.56% |
| Average Lead Time                | 1.89 days |
| Average Signed Delivery Variance | 0.34 days |
| Delayed Orders                   |        32 |
| Defective Orders                 |        17 |
| Short Delivery Orders            |        25 |

### Business Interpretation

The supply chain achieves successful on-time and in-full delivery for seven out of every ten purchase orders.

The observed OTIF rate is 15 percentage points below the target.

At the same order volume of 110, achieving at least 85% OTIF would require 94 successful orders, representing 17 additional successful orders compared with the observed baseline.

This is an illustrative improvement requirement rather than a forecast.

## 6. Supplier Performance Analysis

| Supplier | Orders | OTIF Rate | Avg. Defect Rate | Avg. Lead Time | Tier |
| -------- | -----: | --------: | ---------------: | -------------: | ---- |
| S001     |     19 |    84.21% |            0.12% |      2.11 days | B    |
| S002     |     19 |    63.16% |            1.17% |      1.42 days | C    |
| S003     |     19 |    57.89% |            1.49% |      3.63 days | C    |
| S004     |     19 |    94.74% |            0.05% |      1.05 days | A    |
| S005     |     19 |    52.63% |            0.00% |      1.63 days | C    |
| S006     |      3 |   100.00% |            0.00% |      1.00 days | A    |
| S007     |      3 |    33.33% |            0.60% |      1.67 days | C    |
| S008     |      3 |     0.00% |            2.17% |      1.67 days | C    |
| S009     |      3 |   100.00% |            0.00% |      1.00 days | A    |
| S010     |      3 |   100.00% |            0.00% |      1.67 days | A    |

![Supplier OTIF Performance Comparison](Week_4_Charts/03_Supplier_OTIF_Comparison.png)

### Key Findings

- Four suppliers meet the 85% OTIF target.
- Six suppliers require performance improvement.
- Supplier S004 demonstrates strong performance across a comparatively larger sample of 19 orders.
- Supplier S003 records the highest average lead time at 3.63 days.
- Supplier S005 records an OTIF rate of 52.63% despite having no recorded defects.
- Supplier S008 records zero successful OTIF orders, but its sample contains only three orders.

Supplier decisions should consider transaction volume, operational context, and performance consistency rather than percentage rankings alone.

## 7. Supplier Tier Analysis

| Tier | Suppliers | Orders | Successful OTIF | OTIF Rate |
| ---- | --------: | -----: | --------------: | --------: |
| A    |         4 |     28 |              27 |    96.43% |
| B    |         1 |     19 |              16 |    84.21% |
| C    |         5 |     63 |              34 |    53.97% |

### Business Interpretation

Tier C suppliers account for 29 of the 33 failed OTIF orders, representing 87.88% of total failures.

Targeted supplier improvement initiatives should therefore prioritize Tier C suppliers, particularly those with sufficient transaction volume to support reliable investigation.

Limited-sample suppliers should be monitored before major contractual or procurement decisions are made.

## 8. Product Category Analysis

| Product Category | Orders | OTIF Rate | Avg. Defect Rate | Avg. Lead Time |
| ---------------- | -----: | --------: | ---------------: | -------------: |
| FMCG             |     22 |    95.45% |            0.04% |      1.05 days |
| Electronics      |     22 |    86.36% |            0.10% |      1.95 days |
| Apparel          |     22 |    59.09% |            1.10% |      1.45 days |
| Personal Care    |     22 |    59.09% |            0.00% |      1.64 days |
| Home & Kitchen   |     22 |    50.00% |            1.59% |      3.36 days |

### Key Findings

FMCG and Electronics meet the OTIF target.

Home & Kitchen records the lowest OTIF performance, highest average defect rate, and longest average lead time among the five categories.

Apparel and Personal Care also require improvement.

Personal Care records no defects but achieves only 59.09% OTIF, indicating that delivery and fulfilment issues can exist independently of recorded product quality problems.

## 9. Monthly Performance Trends

![Monthly OTIF Performance Trend](Week_4_Charts/01_Monthly_OTIF_Trend.png)

### Key Findings

- Nine of the eighteen reporting months meet the 85% OTIF target.
- Nine months remain below the target.
- The lowest observed monthly OTIF rate is 20%.
- May through September 2026 records 100% monthly OTIF.

### Business Interpretation

Recent monthly results suggest an improvement in observed delivery performance.

However, most months contain only five purchase orders, and September 2026 represents a partial reporting month.

The improvement should not be interpreted as a confirmed sustainable trend without additional transaction history.

## 10. Delivery and Quality Analysis

| Delivery Status | Orders | Defective Orders | Short Delivery Orders |
| --------------- | -----: | ---------------: | --------------------: |
| Early           |      2 |                0 |                     0 |
| On Time         |     76 |                1 |                     1 |
| Delayed         |     32 |               16 |                    24 |

### Lead-Time Distribution

![Purchase Order Lead-Time Distribution](Week_4_Charts/02_Lead_Time_Distribution.png)

The observed lead time ranges from one to six days, with an average of 1.89 days.

Orders with unusually long lead times require investigation into supplier processing, dispatch, and transportation activities.

### Statistical Hypothesis Testing

**Null hypothesis:** Delivery delay and product defect occurrence are independent.

**Alternative hypothesis:** Delivery delay and product defect occurrence are associated.

| Statistical Metric                            |                     Result |
| --------------------------------------------- | -------------------------: |
| Defective order rate among delayed orders     |                     50.00% |
| Defective order rate among non-delayed orders |                      1.28% |
| Fisher's Exact Test Odds Ratio                |                      77.00 |
| P-value                                       | Approximately 0.0000000012 |
| Significance Threshold                        |                       0.05 |
| Statistical Decision                          |     Reject null hypothesis |

### Business Interpretation

The observed data demonstrates a statistically significant association between delivery delays and product defect occurrence.

Delayed orders should therefore receive additional quality monitoring.

The analysis does not establish that delivery delays directly cause defects. Supplier characteristics, product category, handling conditions, and other unmeasured factors may contribute to the observed association.

## 11. KPI Correlation Analysis

![KPI Correlation Analysis](Week_4_Charts/04_KPI_Correlation.png)

| Variable Relationship             | Pearson Correlation |
| --------------------------------- | ------------------: |
| Lead Time and Delivery Variance   |               0.656 |
| Lead Time and Defect Rate         |               0.460 |
| Lead Time and OTIF                |              -0.561 |
| Delivery Variance and Defect Rate |               0.526 |
| Delivery Variance and OTIF        |              -0.890 |
| Defect Rate and OTIF              |              -0.597 |

### Business Interpretation

Delivery variance demonstrates a strong negative relationship with OTIF performance.

This relationship is partly expected because delivery timing is directly included in the OTIF calculation.

The correlation results support further operational investigation but should not be interpreted as independent causal evidence.

## 12. Week 10 – Anomaly Detection Results

### 12.1 Method Comparison

| Detection Method      | Flagged Orders | Percentage |
| --------------------- | -------------: | ---------: |
| IQR                   |             27 |     24.55% |
| Z-Score               |              6 |      5.45% |
| Isolation Forest      |             11 |     10.00% |
| Combined Unique Flags |             29 |     26.36% |
| Consensus Flags       |             11 |     10.00% |

![Anomaly Detection Method Comparison](Week_10_Evidence/11_Anomaly_Method_Comparison.png)

Different methods identify different forms of unusual behaviour.

The IQR method produces more flags because defect rate and shortfall rate contain many zero values, resulting in zero-IQR boundaries.

Isolation Forest identifies unusual combinations of operational features.

Combining the methods provides a structured investigation queue.

### 12.2 Investigation Priority

| Priority    | Orders | Percentage |
| ----------- | -----: | ---------: |
| High        |      4 |      3.64% |
| Medium      |      7 |      6.36% |
| Low         |     18 |     16.36% |
| Not Flagged |     81 |     73.64% |

![Investigation Priority Distribution](Week_10_Evidence/12_Investigation_Priority_Distribution.png)

All eleven consensus-priority orders failed the OTIF condition.

Among the 29 combined flagged orders:

- 27 demonstrate an operational issue.
- Two demonstrate unusual behaviour without a recorded operational issue.

The remaining 81 unflagged orders should not automatically be considered free of operational problems.

### 12.3 Supplier Anomaly Analysis

| Supplier | Combined Flags | Consensus Flags |
| -------- | -------------: | --------------: |
| S001     |              2 |               0 |
| S002     |              6 |               2 |
| S003     |              8 |               6 |
| S004     |              1 |               0 |
| S005     |              8 |               2 |
| S006     |              0 |               0 |
| S007     |              1 |               0 |
| S008     |              2 |               1 |
| S009     |              0 |               0 |
| S010     |              1 |               0 |

![Supplier Anomaly Comparison](Week_10_Evidence/13_Supplier_Anomaly_Comparison.png)

Supplier S003 contributes six of the eleven consensus-priority orders, representing 54.55% of the priority investigation queue.

Supplier S005 also demonstrates multiple flagged observations.

These suppliers should receive targeted operational investigation.

### 12.4 High-Priority Investigation Orders

| Purchase Order | Supplier | Lead Time | Delivery Variance | Defect Rate | Shortfall Rate |
| -------------- | -------- | --------: | ----------------: | ----------: | -------------: |
| PO-2025-0033   | S003     |    6 days |            2 days |       0.00% |          0.00% |
| PO-2025-0035   | S005     |    3 days |            2 days |       0.00% |         11.11% |
| PO-2025-0023   | S003     |    4 days |             1 day |       6.30% |          6.25% |
| PO-2026-0003   | S003     |    5 days |            2 days |       5.30% |          5.26% |

![Lead-Time and Defect Anomaly Analysis](Week_10_Evidence/14_Lead_Time_Defect_Anomalies.png)

The four high-priority orders demonstrate unusual combinations of delivery delay, extended lead time, defects, or incomplete fulfilment.

They represent the recommended starting point for root-cause investigation.

The visualization displays two of the four detection features. Overlapping observations may appear at the same plotted position.

### 12.5 Model Limitations

- No confirmed anomaly labels are available.
- Accuracy, precision, recall, and F1-score cannot be established.
- The Isolation Forest contamination setting is an exploratory assumption.
- IQR and Z-Score are affected by distribution characteristics.
- Detection was performed on historical records.
- Investigation priorities do not constitute confirmed supplier misconduct or operational severity.
- The module is not a supervised future-risk prediction model.

## 13. Dashboard and Business Intelligence Solution

A two-page interactive Power BI dashboard was developed to support supplier performance monitoring.

### Dashboard Features

- Five primary KPIs in the revised stakeholder-focused dashboard.
- Supplier-level OTIF comparison.
- Monthly performance trends.
- Product category analysis.
- Supplier tier segmentation.
- Delivery status analysis.
- Detailed supplier performance scorecard.
- Supplier and category filters.
- Supplier, category, and month-level drill-down.
- Conditional OTIF alerts against the 85% target.

### Dashboard Validation

- Manual OTIF verification: 3/3 passed.
- Supplier filter testing: passed.
- Product category filter testing: passed.
- Performance Analyzer: 20 measured visual refresh operations below five seconds.
- Maximum measured visual refresh duration: 497 milliseconds.

The performance results apply to individual visual refresh operations and do not establish full dashboard startup performance.

### Deployment Status

The dashboard is available as a local interactive Power BI file and a static PDF export.

Online publication could not be completed because an organizational work account was unavailable.

The mentor advised proceeding with submission without a work account.

Independent peer review and formal stakeholder acceptance remain unconfirmed.

## 14. Data Validation and Analytical Reliability

### 14.1 Cross-Method Validation

Python and SQLite were used to independently calculate metrics from the same transactional source.

| Validation Area           |       Result |
| ------------------------- | -----------: |
| Baseline KPI Checks       |     8/8 PASS |
| Supplier Metric Checks    |   60/60 PASS |
| Supplier Insight Checks   |     4/4 PASS |
| Monthly Metric Checks     | 108/108 PASS |
| Monthly Insight Checks    |     5/5 PASS |
| Total Cross-Method Checks | 185/185 PASS |

These results establish consistency between calculation methods rather than independent verification of source accuracy.

### 14.2 Automated Validation

A total of 14 automated unit tests were completed successfully.

The reporting pipeline includes schema validation, data quality checks, KPI calculation, cross-method comparison, and structured report exports.

### 14.3 Scalability Testing

| Synthetic Records | Processing Time |
| ----------------: | --------------: |
|               110 |  0.0131 seconds |
|             1,100 |  0.0171 seconds |
|            11,000 |  0.0581 seconds |
|           110,000 |  0.5027 seconds |

The results demonstrate local processing capability under synthetic scaling conditions.

They do not represent production infrastructure benchmarks.

### 14.4 Week 10 Validation

| Validation Category         | Passed | Total |
| --------------------------- | -----: | ----: |
| Analytical Integrity Checks |     21 |    21 |
| CSV Export Checks           |     10 |    10 |
| Chart Export Checks         |      4 |     4 |
| Total                       |     35 |    35 |

The CSV checks verify exported file structure and record counts. Chart checks verify file existence and non-empty output.

These checks do not independently establish anomaly detection accuracy or complete visual quality.

## 15. Cross-Source Data Governance Findings

The monthly summary dataset covers five of the ten transactional suppliers.

| Reconciliation Metric                           | Result |
| ----------------------------------------------- | -----: |
| Transactional Suppliers                         |     10 |
| Summary Dataset Suppliers                       |      5 |
| Supplier Coverage                               |    50% |
| Matched Supplier-Category-Month Groups          |     90 |
| Transactional-Only Groups                       |     10 |
| Matched Groups with Equal Order/Shipment Counts |      0 |
| Matched Groups with Equal OTIF Counts           |      0 |

### Business Implications

The datasets may represent different operational populations or reporting grains.

The relationship between purchase orders and aggregated shipments requires clarification from the relevant data owners.

Combining these sources without reconciliation could produce misleading enterprise performance metrics.

Transactional KPIs are therefore reported separately from the monthly summary dataset.

## 16. Actionable Business Recommendations

### Recommendation 1 – Improve Tier C Supplier Performance

**Priority:** High  
**Proposed Owner:** Supplier Management and Procurement  
**Suggested Timeline:** Within 30 days

**Evidence**

Tier C suppliers account for 87.88% of observed OTIF failures.

**Actions**

- Establish supplier-specific corrective action plans.
- Review delivery commitments and fulfilment processes.
- Prioritize suppliers S002, S003, and S005.
- Conduct weekly supplier performance reviews.
- Monitor limited-sample suppliers before major procurement changes.

**Expected Business Impact**

Improved supplier accountability and fewer delivery and fulfilment failures.

**Success Measure**

Progress towards the 85% OTIF target, measured using comparable reporting periods and sufficient transaction volumes.

### Recommendation 2 – Investigate High-Priority Anomalies

**Priority:** High  
**Proposed Owner:** Supply Chain Operations  
**Suggested Timeline:** Within 7–14 days

**Evidence**

Eleven consensus-priority purchase orders were identified, including four high-priority cases.

**Actions**

- Investigate the four high-priority purchase orders first.
- Review the remaining seven medium-priority cases.
- Examine dispatch records, delivery delays, quantity shortages, and quality inspection results.
- Document root causes and corrective actions.
- Establish a recurring anomaly investigation process.

**Expected Business Impact**

Earlier identification of recurring operational issues and improved investigation efficiency.

**Success Measure**

Completion of documented root-cause reviews for all eleven consensus-priority orders.

### Recommendation 3 – Strengthen Quality and Category Monitoring

**Priority:** High  
**Proposed Owner:** Quality Assurance and Category Management  
**Suggested Timeline:** Within 30 days

**Evidence**

Home & Kitchen records 50% OTIF, 1.59% average defect rate, and 3.36 days average lead time.

Delayed orders also demonstrate a higher observed defect occurrence rate.

**Actions**

- Introduce targeted quality inspections for delayed deliveries.
- Review Home & Kitchen supplier processes.
- Investigate packaging, handling, dispatch, and transport conditions.
- Monitor category-level delivery and defect trends.

**Expected Business Impact**

Improved visibility into quality-related risks and reduced recurrence of operational problems.

**Success Measure**

Reduction in defect occurrence and improvement in category-level OTIF relative to a comparable baseline.

### Recommendation 4 – Establish Continuous KPI Monitoring

**Priority:** Medium  
**Proposed Owner:** Business Intelligence and Supply Chain Operations  
**Suggested Timeline:** Within 30–60 days

**Actions**

- Establish a weekly supplier KPI review process.
- Use the interactive Power BI dashboard.
- Monitor suppliers below the 85% OTIF target.
- Assign responsibility for reviewing KPI alerts.
- Publish the dashboard to an authorized organizational workspace.
- Schedule the reporting pipeline after production readiness assessment.

**Expected Business Impact**

Faster identification of performance deterioration and more consistent operational reporting.

**Success Measure**

Regular reporting completion, assigned alert ownership, and documented corrective actions.

### Recommendation 5 – Improve Data Governance and Reconciliation

**Priority:** High  
**Proposed Owner:** Data Governance and Data Engineering  
**Suggested Timeline:** Within 30–60 days

**Evidence**

The monthly summary dataset provides only 50% supplier coverage, and matched reporting groups do not reconcile with transactional volumes.

**Actions**

- Confirm the reporting grain of both datasets.
- Validate purchase order and shipment definitions.
- Investigate missing supplier coverage.
- Establish standardized KPI definitions.
- Introduce automated reconciliation controls.
- Document source ownership and data lineage.

**Expected Business Impact**

Improved reporting reliability and reduced risk of inconsistent business decisions.

**Success Measure**

Documented reconciliation rules, verified source coverage, and resolved or formally explained reporting discrepancies.

## 17. Recommended Implementation Roadmap

| Phase       | Timeline              | Key Actions                                                     |
| ----------- | --------------------- | --------------------------------------------------------------- |
| Immediate   | Days 1–14             | Investigate eleven priority anomalies                           |
| Short Term  | Days 15–30            | Supplier corrective actions and quality monitoring              |
| Medium Term | Days 31–60            | Data reconciliation, dashboard governance, reporting automation |
| Long Term   | Days 61–90 and beyond | Performance reassessment and predictive modelling feasibility   |

The proposed timelines and owners are recommendations and have not been formally approved or assigned.

## 18. Stakeholder Feedback Incorporation

Available milestone reviewer feedback was addressed through:

- Improved data reliability documentation.
- Source lineage and quality assessment.
- Synthetic scalability testing.
- Automated unit tests.
- Actual chart exports and interpretation notes.
- Cross-method analytical validation.
- Dedicated five-KPI Power BI dashboard.
- Anomaly detection methodology.
- Transparent documentation of assumptions and limitations.

Detailed feedback, implemented corrections, supporting evidence, and outstanding actions are documented in:

**Week_10_Stakeholder_Feedback.pdf**

Direct Meesho stakeholder feedback, independent peer review, and formal client acceptance have not been confirmed.

## 19. Analytical Limitations

- The primary dataset contains only 110 purchase orders.
- Five suppliers have fewer than ten recorded orders each.
- Monthly transaction volumes are uneven.
- September 2026 represents a partial reporting month.
- The summary dataset covers only half of the transactional suppliers.
- Cross-source reconciliation remains unresolved.
- Average defect rate is not quantity-weighted.
- Statistical associations do not establish causation.
- Anomaly detection results have no ground-truth labels.
- Future financial savings cannot be reliably estimated from the available information.
- Production predictive modelling has not been completed.
- Scheduled reporting and online dashboard deployment remain proposed or pending.
- Independent peer review and formal stakeholder acceptance remain unconfirmed.

## 20. Future Enhancement Opportunities

The following enhancements are recommended after additional data collection and stakeholder approval:

1. Expand the transactional dataset.
2. Introduce supplier-level historical risk features.
3. Develop a supervised OTIF failure prediction model.
4. Apply chronological training and validation splits.
5. Establish model monitoring and retraining procedures.
6. Implement scheduled reporting automation.
7. Publish dashboards within an authorized workspace.
8. Conduct independent peer and stakeholder reviews.

These activities represent future development opportunities rather than completed production capabilities.

## 21. Conclusion

The Supplier Performance Analytics project establishes a reproducible framework for evaluating delivery reliability, supplier quality, operational efficiency, and unusual historical purchase order behaviour.

The analysis identifies an overall OTIF rate of 70%, which is 15 percentage points below the 85% target.

Tier C suppliers account for most observed OTIF failures, while Home & Kitchen demonstrates the weakest category-level delivery performance.

The Week 10 anomaly detection module identifies eleven consensus-priority purchase orders, providing a structured starting point for operational investigation.

The interactive dashboard, automated analytical checks, cross-method validation, and supporting reports provide a foundation for evidence-based supplier management.

The recommended next steps are targeted supplier corrective actions, anomaly investigation, continuous KPI monitoring, and improved data governance.

Business impact should be assessed after implementation using comparable operational reporting periods and verified performance measurements.

<div style="page-break-after: always;"></div>

## Appendix A – Core Analysis Visualizations

| Evidence File                   | Description                               |
| ------------------------------- | ----------------------------------------- |
| 01_Monthly_OTIF_Trend.png       | Monthly supplier delivery performance     |
| 02_Lead_Time_Distribution.png   | Distribution of purchase order lead times |
| 03_Supplier_OTIF_Comparison.png | Supplier performance against OTIF target  |
| 04_KPI_Correlation.png          | Relationships between operational KPIs    |

**Evidence Location:** Documentation/Week_4_Charts

The corresponding visualizations are embedded in Sections 6, 9, 10, and 11 of this report.

## Appendix B – Week 10 Analytical Evidence

| Evidence File                              | Description                                |
| ------------------------------------------ | ------------------------------------------ |
| 01_IQR_Feature_Summary.csv                 | IQR feature-level detection results        |
| 02_ZScore_Feature_Summary.csv              | Z-Score detection results                  |
| 03_Isolation_Forest_Flagged_Orders.csv     | Isolation Forest flagged records           |
| 04_Anomaly_Method_Comparison.csv           | Detection method comparison                |
| 05_Investigation_Priority_Summary.csv      | Investigation priority distribution        |
| 06_Supplier_Anomaly_Summary.csv            | Supplier-level anomaly analysis            |
| 07_Priority_Investigation_Orders.csv       | Consensus investigation records            |
| 08_Order_Level_Anomaly_Report.csv          | Complete order-level anomaly results       |
| 09_Business_Impact_Summary.csv             | Operational issue classification           |
| 10_Anomaly_Validation_Scorecard.csv        | Analytical integrity validation            |
| 11_Anomaly_Method_Comparison.png           | Detection method visualization             |
| 12_Investigation_Priority_Distribution.png | Investigation priority visualization       |
| 13_Supplier_Anomaly_Comparison.png         | Supplier anomaly comparison                |
| 14_Lead_Time_Defect_Anomalies.png          | Lead-time and defect anomaly visualization |

**Evidence Location:** Documentation/Week_10_Evidence

## Appendix C – Validation Summary

| Validation Activity                       | Result       |
| ----------------------------------------- | ------------ |
| Automated Unit Testing                    | 14/14 PASS   |
| Python and SQLite Cross-Method Validation | 185/185 PASS |
| Manual OTIF Verification                  | 3/3 PASS     |
| Week 10 Analytical Integrity              | 21/21 PASS   |
| Week 10 CSV Export Validation             | 10/10 PASS   |
| Week 10 Chart Export Validation           | 4/4 PASS     |
| Cross-Source Reconciliation               | Unresolved   |
| Independent Peer Review                   | Pending      |
| Online Dashboard Publication              | Pending      |
| Formal Stakeholder Acceptance             | Unconfirmed  |

## Appendix D – Supporting Project Deliverables

- Data profiling and analytical notebook.
- Data inventory and data dictionary.
- Milestone analytical reports.
- Week 4 core analysis visualizations.
- Week 5 cross-source validation evidence.
- Week 7 insight validation and automated reporting evidence.
- Week 8 model deployment brief.
- Week 8 revised five-KPI Power BI dashboard.
- Week 10 stakeholder feedback incorporation report.
- Week 10 anomaly detection evidence.

---

**End of Final Business Report**

**Prepared by Praveen Kumar M**  
**Data Analyst Intern – Cynaris Solutions Pvt. Ltd.**
