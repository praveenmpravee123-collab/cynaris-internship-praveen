# MEESHO SUPPLY CHAIN ANALYTICS

## Week 11 – Integration and Client Acceptance Criteria Review

---

**Prepared by:** Praveen Kumar M.  
**Role:** Data Analyst Intern  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Project:** Meesho Supply Chain – Supplier Performance Analytics  
**Reporting Date:** 26 December 2026  
**Project Stage:** Integration, Validation and Gap Closure  
**Document Version:** 1.0  
**Review Status:** Internal Validation Completed – Mentor Review Pending

---

# 1. Executive Summary

The Week 11 milestone integrates the analytical, technical,
and business deliverables developed throughout the Meesho
Supply Chain Analytics project.

The primary objective is to evaluate the completed solution
against the defined client acceptance criteria, identify
remaining gaps, strengthen supporting evidence, and prepare
the deliverables for mentor and stakeholder review.

The integrated solution includes:

- Data profiling and quality assessment.
- Data cleaning and transformation.
- Supplier performance analytics.
- OTIF and operational KPI calculations.
- Supplier segmentation and tier classification.
- Interactive Power BI dashboards.
- Automated analytical reporting.
- Statistical and machine learning-based anomaly detection.
- Business recommendations and stakeholder documentation.
- Acceptance criteria validation and performance benchmarking.

Five client acceptance criteria were reviewed.

| Acceptance Status    | Count |
| -------------------- | ----: |
| Total Criteria       |     5 |
| Met                  |     4 |
| Partly Met           |     1 |
| Not Met              |     0 |
| Fully Met Percentage |   80% |

The dashboard successfully completed warm visual refreshes
in 0.562 seconds for the Overview page and 0.230 seconds
for the Detailed Analysis page.

Both measurements are below the five-second threshold.
However, initial report opening and online loading have
not been fully validated.

Formal client acceptance remains pending.

# 2. Week 11 Objectives

The objectives of this milestone are:

1. Integrate the existing project deliverables.
2. Revalidate the original source datasets.
3. Recalculate and verify the core business KPIs.
4. Review all five client acceptance criteria.
5. Build a criterion-to-evidence traceability table.
6. Identify and address important deliverable gaps.
7. Strengthen dashboard performance evidence.
8. Prepare updated deliverables for mentor review.

# 3. Integrated Solution Architecture

The project follows an end-to-end analytical workflow.

**Source Data**

- Bus Routes Dataset.
- Journey Records Dataset.
- Monthly Supplier Summary Dataset.

**Data Processing**

- Python and Pandas.
- Schema validation.
- Missing-value and duplicate checks.
- Date transformation.
- Lead-time correction.
- OTIF recalculation.

**Analytical Layer**

- Supplier-level KPI calculations.
- Category-level performance analysis.
- Monthly performance trends.
- Supplier tier classification.
- Anomaly detection.
- Business insight generation.

**Presentation Layer**

- Interactive Power BI dashboards.
- Supplier performance scorecards.
- Conditional OTIF alerts.
- Automated analytical reports.
- PDF documentation.

**Validation Layer**

- Manual OTIF verification.
- KPI reconciliation.
- Dashboard functional testing.
- Performance Analyzer evidence.
- Supplier tier boundary testing.
- Acceptance criteria traceability.

# 4. Deliverable Integration Review

An initial inventory was conducted to assess the availability
of existing project deliverables.

| Inventory Metric           |   Result |
| -------------------------- | -------: |
| Total Files Identified     |       82 |
| Available Non-empty Files  |       81 |
| Empty Files                |        1 |
| Required Folder Validation | 6/6 PASS |

The empty file identified was:

`Documentation/Week_9_Revision_Report.md`

The Week 9 milestone has already received approval.
The empty revision document is retained as an optional
documentation improvement rather than a mandatory
Week 11 acceptance requirement.

Relevant Week 9 revisions and outstanding limitations
are consolidated within this report.

# 5. Source Data Revalidation

All three original source datasets were revalidated.

| Dataset                  | Rows | Columns | Missing Values | Duplicates |
| ------------------------ | ---: | ------: | -------------: | ---------: |
| Bus Routes               |   20 |       8 |              0 |          0 |
| Journey Records          |  110 |      17 |              0 |          0 |
| Monthly Supplier Summary |   90 |      12 |              0 |          0 |

**Source Dataset Validation: 3/3 PASS**

The original source CSV files were retained without
modification.

The journey records cover 18 calendar months from
April 2025 to September 2026.

Two stored lead-time inconsistencies were corrected
within the analytical processing layer.

The processed dataset contains 110 records and
21 columns.

The monthly summary covers only five of the ten
journey-record suppliers. Cross-source differences
in coverage and aggregation remain documented
limitations.

# 6. Integrated Business KPI Validation

The core business metrics were recalculated from
the journey records.

| Business KPI                |      Validated Result |
| --------------------------- | --------------------: |
| Total Orders                |                   110 |
| Total Suppliers             |                    10 |
| Successful OTIF Orders      |                    77 |
| Failed OTIF Orders          |                    33 |
| Overall OTIF Rate           |                70.00% |
| OTIF Target                 |                85.00% |
| OTIF Performance Gap        | -15 percentage points |
| Average Defect Rate         |                 0.56% |
| Corrected Average Lead Time |             1.89 days |
| Average Signed Variance     |             0.34 days |
| Reporting Coverage          |             18 months |

**Integrated KPI Validation: 9/9 PASS**

The average signed variance represents the difference
between actual and committed delivery dates.

Negative values indicate early deliveries, zero indicates
delivery on the committed date, and positive values
indicate delayed deliveries.

# 7. Client Acceptance Criteria Matrix

| ID   | Acceptance Criterion                  | Supporting Evidence                                     | Status     |
| ---- | ------------------------------------- | ------------------------------------------------------- | ---------- |
| AC01 | OTIF verified on three manual samples | Three purchase orders independently recalculated        | MET        |
| AC02 | Dashboard loads in under five seconds | Warm refresh: 0.562 s and 0.230 s; 20/20 visuals passed | PARTLY MET |
| AC03 | Three-level drill-down working        | Supplier, Category and Month hierarchy tested           | MET        |
| AC04 | OTIF alert threshold below 85%        | Conditional formatting and dynamic alert title verified | MET        |
| AC05 | Supplier tiering A/B/C documented     | Ten suppliers classified; 19/19 checks passed           | MET        |

The acceptance matrix represents internal project
validation and does not constitute formal client approval.

# 8. AC01 – Manual OTIF Verification

OTIF measures whether an order was delivered both
on time and in full.

An order is classified as successful when:

- Actual delivery date is on or before the committed
  delivery date.
- Delivered quantity is greater than or equal to the
  ordered quantity.

## 8.1 Manual Sample Results

| Purchase Order | Supplier | On Time | In Full | Manual OTIF | Calculated OTIF |
| -------------- | -------- | ------: | ------: | ----------: | --------------: |
| PO-2025-0001   | S001     |       1 |       1 |           1 |               1 |
| PO-2025-0002   | S002     |       0 |       0 |           0 |               0 |
| PO-2025-0008   | S008     |       1 |       0 |           0 |               0 |

All three manually calculated OTIF results matched
the calculated and stored OTIF values.

**Validation Result: 3/3 PASS**

**Acceptance Status: MET**

# 9. AC02 – Dashboard Performance Validation

Dashboard performance was assessed using the
Power BI Desktop Performance Analyzer.

Two performance recordings were exported as JSON
files.

## 9.1 Performance Evidence Inventory

| Page              | Recorded Events | Completed Visuals |
| ----------------- | --------------: | ----------------: |
| Overview          |             189 |                15 |
| Detailed Analysis |              52 |                 5 |
| Total             |             241 |                20 |

## 9.2 Measurement Methodology

The actual refresh action was identified using
the event source label:

`UserAction_Refresh`

Visual completion timestamps were obtained from:

`Visual Container Lifecycle`

Page-level visual refresh duration was calculated as:

**Last Visual Completion Timestamp - Refresh Start Timestamp**

Individual visual durations were not added together
because visual execution may overlap.

## 9.3 Performance Results

| Metric                           |  Overview | Detailed Analysis |
| -------------------------------- | --------: | ----------------: |
| Expected Visuals                 |        15 |                 5 |
| Completed Visuals                |        15 |                 5 |
| Unique Visuals                   |        15 |                 5 |
| Maximum Visual Duration          |    484 ms |            206 ms |
| Page Refresh Duration            |    562 ms |            230 ms |
| Page Refresh Duration in Seconds |     0.562 |             0.230 |
| Target                           | Below 5 s |         Below 5 s |
| Refresh Validation               |      PASS |              PASS |

The Overview page refresh duration was 88.76%
below the five-second threshold.

The Detailed Analysis page refresh duration was
95.40% below the five-second threshold.

## 9.4 Validation Summary

- Individual Visual Validation: 20/20 PASS.
- Page Refresh Validation: 2/2 PASS.
- Warm Refresh Performance Target: MET.

## 9.5 Measurement Limitations

The measurements represent warm visual refreshes
within an existing Power BI Desktop session.

They do not represent:

- Initial Power BI application startup.
- Cold report opening time.
- Online Power BI Service loading.
- Performance under concurrent user activity.
- Production-scale network conditions.

The results represent one recorded refresh per page.
Performance was measured before the final
presentation-only column heading correction.

Additional repeated loading tests and mentor
confirmation are recommended.

**Acceptance Status: PARTLY MET**

# 10. AC03 – Three-Level Drill-Down Validation

The supplier performance dashboard contains
the following hierarchy:

1. Supplier ID.
2. Product Category.
3. Year and Month.

## 10.1 Functional Validation

| Test             | Observed Result                  | Status |
| ---------------- | -------------------------------- | ------ |
| Supplier Level   | S001 selected                    | PASS   |
| Category Level   | Electronics displayed            | PASS   |
| Month Level      | Monthly performance displayed    | PASS   |
| Drill-up         | Returned through hierarchy       | PASS   |
| Reset Validation | Original dashboard KPIs restored | PASS   |

The hierarchy was manually tested within
Power BI Desktop.

The dashboard returned to its original unfiltered
state after drill-up and reset.

**Acceptance Status: MET**

# 11. AC04 – OTIF Alert Threshold Validation

The dashboard uses an OTIF target of 85%.

## 11.1 Alert Rules

| OTIF Condition  | Alert Colour | Status       |
| --------------- | ------------ | ------------ |
| Below 85%       | Red          | Below Target |
| At or above 85% | Green        | Target Met   |

The conditional formatting rules are supported
by a dynamic alert title.

## 11.2 Runtime Validation

| Test Case           | OTIF Rate | Expected Alert | Result |
| ------------------- | --------: | -------------- | ------ |
| Overall Performance |    70.00% | Red            | PASS   |
| Supplier S001       |    84.21% | Red            | PASS   |
| Supplier S004       |    94.74% | Green          | PASS   |

The alert responds to supplier filter selections.

The configured rules assign the exact 85%
threshold to the target-met category.

The implemented functionality is a visual
dashboard alert.

Automated email notifications and scheduled
external alert delivery have not been implemented.

**Acceptance Status: MET**

# 12. AC05 – Supplier Tiering Validation

Supplier tiers are assigned according to the
calculated supplier-level OTIF rate.

## 12.1 Classification Rules

| Tier | OTIF Threshold             | Interpretation       |
| ---- | -------------------------- | -------------------- |
| A    | At least 85%               | High Performing      |
| B    | At least 70% but below 85% | Improvement Required |
| C    | Below 70%                  | High Priority        |

## 12.2 Supplier Classification Results

| Supplier | Orders |    OTIF | Tier |
| -------- | -----: | ------: | ---- |
| S001     |     19 |  84.21% | B    |
| S002     |     19 |  63.16% | C    |
| S003     |     19 |  57.89% | C    |
| S004     |     19 |  94.74% | A    |
| S005     |     19 |  52.63% | C    |
| S006     |      3 | 100.00% | A    |
| S007     |      3 |  33.33% | C    |
| S008     |      3 |   0.00% | C    |
| S009     |      3 | 100.00% | A    |
| S010     |      3 | 100.00% | A    |

## 12.3 Tier Distribution

| Tier  | Suppliers | Percentage |
| ----- | --------: | ---------: |
| A     |         4 |        40% |
| B     |         1 |        10% |
| C     |         5 |        50% |
| Total |        10 |       100% |

## 12.4 Boundary Validation

| Test OTIF | Expected Tier | Actual Tier | Status |
| --------- | ------------- | ----------- | ------ |
| 0.00%     | C             | C           | PASS   |
| 69.99%    | C             | C           | PASS   |
| 70.00%    | B             | B           | PASS   |
| 84.99%    | B             | B           | PASS   |
| 85.00%    | A             | A           | PASS   |
| 100.00%   | A             | A           | PASS   |

## 12.5 Validation Scorecard

| Validation Category      | Result     |
| ------------------------ | ---------- |
| Supplier Classification  | 10/10 PASS |
| Tier Distribution        | 3/3 PASS   |
| Synthetic Boundary Tests | 6/6 PASS   |
| Total                    | 19/19 PASS |

Five suppliers have only three recorded orders each.

Their tier classifications are mathematically
correct but should be interpreted cautiously
because of the limited sample size.

**Acceptance Status: MET**

# 13. Gap Closure and Deliverable Improvements

The integration review identified opportunities
to strengthen the existing solution.

| Gap                                     | Corrective Action                                         | Status        |
| --------------------------------------- | --------------------------------------------------------- | ------------- |
| Limited page-level performance evidence | Calculated refresh durations from JSON timestamps         | PARTLY CLOSED |
| Inconsistent variance terminology       | Standardized both dashboard pages to Avg. Variance (Days) | CLOSED        |
| Outdated dashboard PDF                  | Exported updated v2 dashboard PDF                         | CLOSED        |
| Empty Week 9 revision document          | Consolidated relevant revisions in this report            | OPTIONAL      |
| Online dashboard publishing             | Documented account-access blocker and requested guidance  | PENDING       |
| Independent peer review                 | Requested guidance; independent review not confirmed      | PENDING       |

## 13.1 Dashboard Terminology Correction

The Detailed Analysis scorecard previously used
the heading:

**Avg. Delay (Days)**

The heading was corrected to:

**Avg. Variance (Days)**

This terminology accurately reflects the signed
difference between actual and committed delivery dates.

The Overview page was verified to use the
correct terminology.

No underlying KPI calculation or DAX measure
was changed during the presentation correction.

The overall variance remained 0.34 days,
and supplier S010 retained its negative
variance of -0.33 days.

## 13.2 Updated Dashboard Deliverables

The following files were updated:

- Supplier_Performance_Dashboard_v2.pbix
- Supplier_Performance_Dashboard_v2.pdf

The original version-one dashboard files
were preserved.

# 14. Consolidated Validation Scorecard

| Validation Activity                 | Result     |
| ----------------------------------- | ---------- |
| Project Folder Validation           | 6/6 PASS   |
| Source Dataset Validation           | 3/3 PASS   |
| Integrated KPI Validation           | 9/9 PASS   |
| Manual OTIF Verification            | 3/3 PASS   |
| Individual Visual Performance       | 20/20 PASS |
| Page Refresh Performance            | 2/2 PASS   |
| Supplier Tiering Validation         | 19/19 PASS |
| Supplier Tiering Evidence Export    | 3/3 PASS   |
| Acceptance Criteria Evidence Export | 2/2 PASS   |
| Performance Evidence Export         | 2/2 PASS   |

These results represent individual validation
activities and supporting export checks.

They do not represent a formal client acceptance
score or independent certification.

# 15. Week 11 Evidence Register

The following supporting files are stored in:

`Documentation/Week_11_Evidence`

| ID  | Evidence File                         | Purpose                                  |
| --- | ------------------------------------- | ---------------------------------------- |
| E01 | 01_Overview_Performance.json          | Raw Overview performance events          |
| E02 | 02_Detailed_Analysis_Performance.json | Raw Detailed Analysis performance events |
| E03 | 03_Supplier_Tiering_Validation.csv    | Supplier classification verification     |
| E04 | 04_Tier_Distribution_Validation.csv   | Tier distribution verification           |
| E05 | 05_Tier_Boundary_Validation.csv       | Classification boundary tests            |
| E06 | 06_Client_Acceptance_Criteria.csv     | Initial acceptance criteria matrix       |
| E07 | 07_Acceptance_Status_Summary.csv      | Acceptance status summary                |
| E08 | 08_Page_Refresh_Performance.csv       | Page-level refresh measurements          |
| E09 | 09_Individual_Visual_Performance.csv  | Individual visual timings                |

The analytical notebook provides additional
evidence for source validation, KPI recalculation,
manual OTIF verification and tiering logic.

The initial acceptance criteria CSV preserves
the assessment recorded before the additional
page-level performance analysis.

# 16. Outstanding Dependencies and Limitations

## 16.1 Online Dashboard Publishing

Power BI Service publishing requires access
to an eligible organizational account.

The available personal account was not accepted
by the service.

Mentor guidance previously indicated that
submission could proceed without a work account.

Further clarification regarding an authorized
workspace or alternative publishing arrangement
has been requested.

Online dashboard publishing remains pending.

## 16.2 Independent Peer Review

Internal self-review and dashboard revisions
have been completed.

An independent peer heuristic review has not
been confirmed.

No independent reviewer approval is claimed.

## 16.3 Performance Testing

Warm dashboard refresh performance has been
verified using recorded timestamps.

Initial report opening and online performance
require further validation.

## 16.4 Dataset Limitations

Five suppliers have limited order samples.

The monthly summary dataset does not cover
all suppliers in the journey records.

The analytical findings should be interpreted
within these coverage limitations.

## 16.5 Formal Client Acceptance

The acceptance criteria assessment represents
an internal project review.

Formal acceptance from the client business head
has not been obtained.

# 17. Business Findings and Recommendations

The integrated analysis identifies an overall
OTIF rate of 70%, which is 15 percentage points
below the target.

Five suppliers are classified as Tier C,
and six suppliers fall below the 85% OTIF target.

The recommended business priorities are:

1. Initiate corrective action plans for
   underperforming suppliers.

2. Investigate recurring delivery delays,
   quantity shortfalls and quality issues.

3. Prioritize high-confidence anomaly cases
   identified during Week 10 analysis.

4. Establish regular supplier performance
   monitoring using the validated dashboard.

5. Improve source-data reconciliation and
   supplier coverage.

These recommendations are proposed actions.
Their operational impact has not yet been
measured or confirmed by the client.

# 18. Mentor Review Request

The mentor is requested to review the
integrated solution from the perspective
of the client's business head.

The proposed review should assess:

- Accuracy and reliability of OTIF calculations.
- Clarity and usefulness of dashboard KPIs.
- Suitability of supplier performance classifications.
- Functionality of the three-level drill-down.
- Appropriateness of the OTIF alert threshold.
- Sufficiency of the recorded refresh evidence.
- Practical relevance of business recommendations.
- Acceptability of the remaining publishing
  and independent peer review dependencies.

## Review Decision

| Review Item              | Status  |
| ------------------------ | ------- |
| Mentor Review            | Pending |
| Additional Feedback      | Pending |
| Formal Client Acceptance | Pending |

This section records the proposed review scope.
It does not indicate that mentor approval
has already been received.

# 19. Final Acceptance Status

| Criterion                            | Final Internal Status |
| ------------------------------------ | --------------------- |
| AC01 – Manual OTIF Verification      | MET                   |
| AC02 – Dashboard Loading Performance | PARTLY MET            |
| AC03 – Three-Level Drill-Down        | MET                   |
| AC04 – OTIF Alert Threshold          | MET                   |
| AC05 – Supplier Tiering              | MET                   |

**Total Acceptance Criteria: 5**

**Fully Met: 4**

**Partly Met: 1**

**Not Met: 0**

**Fully Met Percentage: 80%**

The solution is ready for mentor review,
subject to the documented outstanding
dependencies and measurement limitations.

# 20. Conclusion

The Week 11 integration milestone consolidated
the existing Meesho Supply Chain Analytics
deliverables and established traceability
between client requirements, analytical
results and supporting evidence.

Manual OTIF calculations, dashboard drill-down,
visual alert thresholds and supplier tiering
were successfully validated.

Both dashboard pages demonstrated warm
refresh performance below one second.

Dashboard terminology was standardized,
and the updated dashboard files were prepared.

The remaining limitations concern initial
dashboard loading, online publishing,
independent peer review and formal acceptance.

The integrated solution provides a validated
foundation for the final project submission
and stakeholder review.

---

**Prepared by:** Praveen Kumar M.  
**Designation:** Data Analyst Intern  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Date:** 26 December 2026

---

**End of Report**
