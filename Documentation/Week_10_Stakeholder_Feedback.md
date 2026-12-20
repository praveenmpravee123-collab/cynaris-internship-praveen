# MEESHO – SUPPLY CHAIN ANALYTICS

## Week 10 – Stakeholder Feedback Incorporation Report

**Prepared by:** Praveen Kumar M  
**Role:** Data Analyst Intern  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Project:** Supplier Performance Analytics  
**Date:** 20 December 2026

---

## 1. Purpose

This document consolidates available milestone reviewer feedback, records the improvements implemented throughout the project, and identifies outstanding actions required before final project handover.

The objective is to improve analytical reliability, dashboard usability, business relevance, documentation quality, and reproducibility.

## 2. Feedback Sources

The feedback incorporated in this report is based on:

- Milestone reviewer assessments.
- Milestone revision requests.
- Mentor guidance regarding dashboard submission.
- Internal analytical and dashboard self-review.

Direct feedback from Meesho business stakeholders and independent peer reviewers has not been confirmed. Therefore, milestone reviewer feedback is distinguished from formal client acceptance.

## 3. Feedback Incorporation Summary

| Milestone | Feedback Area                        | Improvement Implemented                                                                         | Status              |
| --------- | ------------------------------------ | ----------------------------------------------------------------------------------------------- | ------------------- |
| Week 1    | Data reliability and lineage         | Added reliability metrics, source documentation, and transformation lineage                     | Implemented         |
| Week 3    | Scalability and automated validation | Conducted synthetic scalability testing and automated data validation                           | Implemented         |
| Week 4    | Visualization evidence               | Prepared four chart files and detailed interpretation notes                                     | Revision prepared   |
| Week 6    | Advanced analytics and assumptions   | Added anomaly detection, sample-size limitations, and proposed predictive modelling methodology | Partially addressed |
| Week 8    | Stakeholder-focused KPI dashboard    | Created a dedicated five-KPI interactive Power BI dashboard                                     | Resubmitted         |
| Week 9    | Dashboard publication and review     | Prepared local interactive dashboard, PDF export, and self-review documentation                 | Partially addressed |

## 4. Week 1 – Data Reliability and Lineage

### Feedback Area

Strengthen data reliability measurements and document how source data is transformed into business KPIs.

### Improvements Implemented

- Assessed completeness and uniqueness across three source datasets.
- Validated supplier and route relationships.
- Identified two lead-time inconsistencies and recalculated lead time using transaction dates.
- Documented KPI calculation logic and transformation lineage.
- Identified incomplete supplier coverage in the monthly summary dataset.

### Evidence

- Data inventory and data dictionary.
- Milestone 1 report.
- Data profiling notebook.
- Week 5 cross-source validation evidence.

### Outcome

Improved transparency and reproducibility of the analytical pipeline.

## 5. Week 3 – Scalability and Automated Validation

### Feedback Area

Extend the analytical pipeline beyond the original dataset size and strengthen automated validation.

### Improvements Implemented

Synthetic scalability testing was conducted at four dataset sizes:

| Records | Processing Time |
| ------: | --------------: |
|     110 |  0.0131 seconds |
|   1,100 |  0.0171 seconds |
|  11,000 |  0.0581 seconds |
| 110,000 |  0.5027 seconds |

Additionally:

- Completed 14 automated unit tests.
- Implemented a reusable reporting pipeline.
- Cross-validated analytical results using Python and SQLite.
- Completed 185 out of 185 cross-validation checks.

### Evidence

- Milestone 3 report.
- Week 7 Insight Validation Report.
- Week 7 automated reporting evidence.

### Outcome

Improved confidence in analytical consistency and demonstrated processing scalability under synthetic test conditions.

These timings represent local data-processing tests, not production dashboard loading performance.

## 6. Week 4 – Visualization Evidence

### Feedback Area

Provide actual visualizations and detailed interpretation notes to support analytical conclusions.

### Improvements Implemented

Prepared four visualizations:

1. Monthly OTIF trend.
2. Lead-time distribution.
3. Supplier OTIF comparison.
4. KPI correlation analysis.

Each visualization was supported by business interpretation and analytical limitations.

### Evidence

- Week_4_Core_Analysis_Report.pdf
- Week_4_Charts folder
- Week_4_Revised_Submission.zip

### Outcome

Improved traceability between visual evidence and business findings.

Reviewer acceptance of the revised submission has not been confirmed.

## 7. Week 6 – Advanced Analytics and Methodological Assumptions

### Feedback Area

Strengthen advanced analytical capabilities through predictive modelling or deeper cohort analysis, and clarify assumptions and potential biases.

### Improvements Implemented

- Supplier performance segmentation.
- Product category performance analysis.
- Monthly performance trend analysis.
- Statistical hypothesis testing.
- Sample-size limitations.
- Cross-source reconciliation assessment.
- Proposed predictive model deployment methodology.
- Week 10 anomaly detection module.

The anomaly detection module applies three complementary methods:

| Method                         | Flagged Orders |
| ------------------------------ | -------------: |
| IQR                            |             27 |
| Z-Score                        |              6 |
| Isolation Forest               |             11 |
| Combined unique flagged orders |             29 |
| Consensus investigation orders |             11 |

### Evidence

- Milestone 3 report.
- Week 5 Core Analysis Report.
- Week 8 Model Deployment Brief.
- Week 10 anomaly detection evidence.

### Outcome

Extended the project from descriptive analysis to statistical testing and unsupervised anomaly detection.

Supervised predictive modelling and deeper cohort analysis remain potential future improvements. A production predictive model has not been trained or deployed.

## 8. Week 8 – Stakeholder-Focused KPI Dashboard

### Feedback Area

Provide a clear draft dashboard containing three to five specific KPIs tailored to Meesho Supply Chain stakeholders.

### Improvements Implemented

Created a dedicated interactive Power BI dashboard containing exactly five primary KPIs.

| KPI                              |     Value |
| -------------------------------- | --------: |
| Total Orders                     |       110 |
| OTIF Rate                        |    70.00% |
| Average Defect Rate              |     0.56% |
| Average Lead Time                | 1.89 days |
| Average Signed Delivery Variance | 0.34 days |

The dashboard also includes:

- Supplier-wise OTIF comparison.
- Monthly performance trends.
- Product category comparisons.
- Supplier tier distribution.
- Delivery status distribution.
- Interactive supplier and category filters.
- Conditional OTIF alerts against the 85% target.
- Detailed supplier performance scorecard.

Supplier and category filter tests were completed successfully.

### Evidence

- Week_8_Draft_Dashboard.pbix
- Week_8_Draft_Dashboard.pdf
- Week_8_Revised_Submission.zip

### Outcome

The revised dashboard directly addresses the requested KPI scope and improves stakeholder-focused performance monitoring.

The revised dashboard supersedes the earlier six-KPI dashboard described in the Week 8 presentation. Reviewer approval remains pending confirmation.

## 9. Week 9 – Dashboard Publication and Review

### Submission Constraint

Power BI Service publication could not be completed because an organizational work account was unavailable.

### Mentor Guidance

The mentor advised proceeding with submission without a work account.

### Improvements Implemented

- Developed a two-page interactive Power BI dashboard.
- Implemented supplier, category, and month-level drill-down.
- Added conditional OTIF alerts.
- Completed manual OTIF verification for three purchase orders.
- Conducted dashboard performance testing.
- Exported the dashboard to PDF.
- Documented internal self-review and revisions.

### Performance Evidence

All 20 measured visual refresh operations completed within 5 seconds, with a maximum recorded visual refresh duration of 497 milliseconds.

These measurements represent individual visual refresh durations rather than total application startup or full dashboard loading time.

### Outstanding Actions

- Online dashboard publication.
- Independent peer review.
- Formal stakeholder acceptance.

## 10. Week 10 – Additional Analytical Improvements

The anomaly detection module was developed to support proactive investigation of unusual historical supplier performance.

### Results

| Metric                                    | Result |
| ----------------------------------------- | -----: |
| Purchase orders analysed                  |    110 |
| Suppliers analysed                        |     10 |
| Combined flagged orders                   |     29 |
| High-priority investigation orders        |      4 |
| Medium-priority investigation orders      |      7 |
| Low-priority investigation orders         |     18 |
| Flagged orders with operational issues    |     27 |
| Flagged orders without operational issues |      2 |

Supplier S003 contributed six of the eleven high- and medium-priority investigation orders.

### Validation Evidence

| Validation Category         | Result     |
| --------------------------- | ---------- |
| Analytical integrity checks | 21/21 PASS |
| CSV export checks           | 10/10 PASS |
| Chart export checks         | 4/4 PASS   |

A total of ten CSV reports and four visualization files were generated.

These checks establish data and output integrity, not anomaly detection accuracy.

## 11. Business Recommendations

### Recommendation 1 – Prioritize Supplier Investigations

Investigate the eleven consensus-flagged purchase orders, beginning with the four high-priority cases.

Give particular attention to supplier S003 and the Home & Kitchen category.

### Recommendation 2 – Strengthen Supplier Performance Monitoring

Use the Power BI dashboard to monitor OTIF, defects, lead time, and delivery variance.

Review suppliers below the 85% OTIF target and establish corrective action plans.

### Recommendation 3 – Improve Data Governance

Resolve differences between transactional purchase order records and monthly supplier summaries before combining them for enterprise reporting.

Confirm supplier coverage, reporting definitions, aggregation grain, and source ownership.

## 12. Outstanding Improvements and Action Plan

| Action                                            | Priority | Proposed Owner          | Status      |
| ------------------------------------------------- | -------- | ----------------------- | ----------- |
| Investigate high-priority anomaly records         | High     | Supply Chain Operations | Recommended |
| Review underperforming suppliers                  | High     | Supplier Management     | Recommended |
| Reconcile cross-source reporting differences      | High     | Data Governance Team    | Pending     |
| Conduct independent dashboard review              | Medium   | Project Reviewer        | Pending     |
| Publish dashboard to an authorized workspace      | Medium   | BI Administrator        | Pending     |
| Develop and validate supervised predictive models | Medium   | Data Science Team       | Proposed    |
| Schedule automated reporting pipeline             | Medium   | Data Engineering Team   | Proposed    |
| Obtain formal stakeholder acceptance              | High     | Project Stakeholders    | Pending     |

The proposed owners represent suggested business responsibilities and have not been formally assigned.

## 13. Limitations

- The transactional dataset contains only 110 purchase orders.
- Five suppliers have fewer than ten purchase orders each.
- The monthly summary dataset covers only five of the ten transactional suppliers.
- Cross-source reporting differences remain unresolved.
- IQR is sensitive to zero-IQR features.
- Z-Score is sensitive to skewed distributions.
- Isolation Forest contamination was set to an exploratory assumption of 10%.
- Investigation priorities are based on analyst-defined method agreement.
- No ground-truth anomaly labels are available.
- Independent peer review and direct stakeholder acceptance have not been confirmed.
- Production deployment and scheduled automation remain proposed activities.

## 14. Conclusion

Available milestone reviewer feedback has been incorporated through improvements in data validation, scalability testing, analytical documentation, visualization evidence, KPI dashboard design, and anomaly detection.

The project now provides a stronger analytical foundation for supplier performance monitoring and evidence-based operational investigation.

Outstanding actions have been documented transparently to support future stakeholder review, production readiness, and final project handover.

---
