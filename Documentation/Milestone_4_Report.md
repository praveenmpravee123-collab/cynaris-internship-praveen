# Milestone 4 – Dashboard v1 and Review

## Meesho Supply Chain Analytics – Supplier Performance Analytics

**Prepared by:** Praveen Kumar M  
**Role:** Data Analyst Intern  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Date:** 12 December 2026

## 1. Executive Summary

This milestone focuses on developing an interactive Power BI dashboard to monitor supplier performance, delivery reliability, product quality, and lead time efficiency.

The dashboard analyzes 110 purchase orders across 10 suppliers and five product categories, covering April 2025 to September 2026.

## 2. Data Preparation and Modelling

- Prepared a dashboard-ready dataset containing 110 records and 31 columns.
- Verified zero missing values and duplicate records.
- Created a dedicated date dimension table.
- Established an active one-to-many relationship between the date table and supplier performance data.
- Developed DAX measures for business KPIs and performance monitoring.

## 3. Key Performance Indicators

| KPI                    |                Result |
| ---------------------- | --------------------: |
| Total Purchase Orders  |                   110 |
| OTIF Rate              |                70.00% |
| OTIF Target            |                85.00% |
| OTIF Performance Gap   | -15 percentage points |
| Average Defect Rate    |                 0.56% |
| Average Lead Time      |             1.89 days |
| Average Delivery Delay |             0.34 days |
| Total Suppliers        |                    10 |
| Successful OTIF Orders |                    77 |
| Failed OTIF Orders     |                    33 |

Average delivery delay represents the signed difference between actual and committed delivery dates.

## 4. Dashboard Development

### Page 1 – Supplier Performance Overview

- Six primary KPI cards.
- Supplier-wise OTIF performance.
- Monthly OTIF trend.
- Product category OTIF comparison.
- Supplier tier distribution.
- Delivery status distribution.
- Supplier and product category slicers.
- Conditional performance alerts based on the 85% OTIF target.

### Page 2 – Supplier Detailed Analysis

- Supplier-wise defect rate analysis.
- Supplier-wise lead time analysis.
- Detailed supplier performance scorecard.
- Supplier tier classification.
- Sample size reliability indicators.
- Conditional OTIF formatting.

## 5. Interactive Functionality

The dashboard supports a three-level drill-down hierarchy:

**Supplier → Product Category → Month**

Supplier and product category slicers were tested successfully. KPI cards and associated visuals responded to the selected filters.

The dashboard was reset to its unfiltered state before PDF export.

## 6. Supplier Performance Classification

| Tier | OTIF Criteria    | Suppliers |
| ---- | ---------------- | --------: |
| A    | 85% and above    |         4 |
| B    | 70% to below 85% |         1 |
| C    | Below 70%        |         5 |

The classification thresholds were defined for this analysis.

Five suppliers have only three purchase orders each and are flagged as limited samples. Their performance should be interpreted cautiously.

## 7. Key Business Findings

- Overall OTIF performance is 70%, which is 15 percentage points below the target.
- Four suppliers meet the OTIF target, while six suppliers fall below it.
- FMCG achieves the highest category OTIF rate at 95.45%.
- Home & Kitchen records the lowest category OTIF rate at 50%.
- Supplier S008 records the highest average defect rate at 2.17%.
- Supplier S003 records the highest average lead time at 3.63 days.
- Delivery distribution consists of 76 on-time, 32 delayed, and two early deliveries.

## 8. Manual OTIF Verification

Three purchase orders were independently verified using delivery dates and quantities.

| Purchase Order | Stored OTIF | Manual OTIF | Status |
| -------------- | ----------: | ----------: | ------ |
| PO-2025-0001   |           1 |           1 | PASS   |
| PO-2025-0002   |           0 |           0 | PASS   |
| PO-2025-0008   |           0 |           0 | PASS   |

**Validation Results:**

- Total samples: 3
- Passed: 3
- Failed: 0
- Success rate: 100%

All manually verified results matched the original and calculated OTIF values.

## 9. Dashboard Performance Testing

Power BI Performance Analyzer and manual stopwatch measurements were used to evaluate dashboard responsiveness.

| Performance Test                          |      Observed Duration | Status       |
| ----------------------------------------- | ---------------------: | ------------ |
| Overview page – slowest visual            |                 497 ms | PASS         |
| Detailed analysis – slowest visual        |                 267 ms | PASS         |
| Warm page navigation                      | Approximately 1 second | PASS         |
| Cold-start application and report loading |          16.96 seconds | Above target |

All 20 individual visual refresh durations were below five seconds.

Warm page navigation met the five-second target. However, cold-start loading exceeded the target because the measurement included Power BI application startup and report initialization.

Individual visual refresh durations should not be interpreted as total page loading times.

## 10. Dashboard Self-Review

A preliminary self-review was conducted to assess dashboard quality.

| Review Criteria                 | Result |
| ------------------------------- | ------ |
| KPI accuracy                    | PASS   |
| Dashboard readability           | PASS   |
| Consistent colour scheme        | PASS   |
| OTIF target visibility          | PASS   |
| Interactive slicers             | PASS   |
| Drill-down functionality        | PASS   |
| Supplier scorecard completeness | PASS   |
| Manual OTIF verification        | PASS   |
| PDF export completeness         | PASS   |

Both dashboard pages were successfully exported and visually inspected.

This self-review does not constitute an independent peer review.

## 11. Proposed Revision List

| Revision                                             | Priority | Status   |
| ---------------------------------------------------- | -------- | -------- |
| Improve cold-start loading performance               | Medium   | Proposed |
| Improve supplier sample size coverage                | High     | Proposed |
| Obtain independent peer feedback                     | High     | Pending  |
| Publish to an authorized Power BI workspace          | High     | Pending  |
| Incorporate mentor feedback into the final dashboard | High     | Pending  |

## 12. Publishing and Peer Review Status

The dashboard has been completed and saved locally in Power BI Desktop.

Online publishing requires access to an authorized Microsoft work or school account, which is currently unavailable.

An alternative submission approach using a dashboard PDF and self-review has been communicated to the mentor through WhatsApp. Approval is pending.

Independent peer review and online publishing have not yet been completed.

## 13. Deliverables

| Deliverable                            | Status    |
| -------------------------------------- | --------- |
| supplier_performance_data.csv          | Completed |
| Supplier_Performance_Dashboard_v1.pbix | Completed |
| Supplier_Performance_Dashboard_v1.pdf  | Completed |
| data_profiling.ipynb                   | Updated   |
| Milestone_4_Report.md                  | Prepared  |

The PDF provides a static dashboard preview. Interactive filtering and drill-down functionality remain available in the original Power BI report.

## 14. Limitations

- The dataset contains only 110 purchase orders.
- Five suppliers have limited sample sizes.
- September 2026 represents a partial reporting month.
- Cold-start loading exceeded five seconds.
- PDF exports do not support interactive functionality.
- Online publishing and independent peer review remain pending.

## 15. Conclusion

The first version of the supplier performance dashboard has been successfully developed, tested, and exported.

The dashboard provides actionable insights into supplier reliability, product quality, delivery performance, and operational efficiency.

The completed dashboard establishes a foundation for Milestone 5, which will focus on final dashboard refinement and strategic business recommendations.

Final acceptance of the alternative submission approach remains subject to mentor approval.
