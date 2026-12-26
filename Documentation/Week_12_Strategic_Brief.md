# MEESHO | SUPPLY CHAIN ANALYTICS

## Final Strategic Brief

**Prepared by:** Praveen Kumar M.  
**Role:** Data Analyst Intern  
**Organisation:** Cynaris Solutions Pvt. Ltd.  
**Reporting Period:** April 2025 – September 2026  
**Date:** 26 December 2026

## 1. Situation

The project evaluates supplier reliability, delivery performance and product quality across 110 purchase orders, 10 suppliers and five product categories over an 18-month reporting period.

The primary business objective is to improve On-Time In-Full (OTIF) delivery performance towards the 85% target while reducing delivery delays, quantity shortfalls and quality defects.

An integrated analytics workflow was developed using Python, data validation, statistical analysis, anomaly detection and an interactive Power BI dashboard.

## 2. Key Findings

| Performance Indicator           |               Result |
| ------------------------------- | -------------------: |
| Total Purchase Orders           |                  110 |
| Overall OTIF                    |               70.00% |
| OTIF Target                     |               85.00% |
| OTIF Performance Gap            | 15 percentage points |
| Successful / Failed OTIF Orders |              77 / 33 |
| Average Defect Rate             |                0.56% |
| Average Lead Time               |            1.89 days |
| Average Delivery Variance       |           +0.34 days |
| Suppliers Below OTIF Target     |              6 of 10 |

- **Supplier concentration:** Five Tier C suppliers account for 29 of the 33 failed OTIF orders (87.88%). S002, S003 and S005 represent priority suppliers with larger observed order volumes.
- **Category performance:** Home & Kitchen records the lowest OTIF at 50.00%, followed by Apparel and Personal Care at 59.09% each.
- **Delivery reliability:** 32 orders were delayed, representing 29.09% of all purchase orders.
- **Anomaly detection:** Eleven orders were flagged by at least two analytical methods, including four high-priority investigation cases.

## 3. Business Implications

The 15-percentage-point OTIF gap indicates opportunities to improve supplier reliability and inventory availability. Repeated delays and incomplete deliveries may increase operational disruption, replenishment uncertainty and customer dissatisfaction.

Targeted intervention among underperforming suppliers offers a more focused improvement opportunity than applying identical corrective actions across all suppliers.

Five suppliers have only three observed orders each. Their performance classifications should therefore be interpreted cautiously. Differences between order-level and monthly-summary data also require reconciliation before broader business conclusions are drawn.

<div style="page-break-before: always;"></div>

## 4. Prioritised Strategic Recommendations

### Priority 1 — Supplier Performance Recovery

**Proposed Owner:** Procurement and Supplier Management  
**Timeline:** Within 30 days

Initiate corrective action plans for S002, S003 and S005. Review delivery commitments, fulfilment shortfalls and recurring operational issues through weekly supplier performance meetings.

**Expected Impact:** Improved OTIF reliability and reduced failed deliveries. At the observed volume of 110 orders, achieving at least 85% OTIF would require 94 successful orders, representing 17 additional successes compared with the current baseline.

**Success Measure:** Overall OTIF of at least 85%, supported by improved supplier-level performance.

### Priority 2 — Quality and Anomaly Investigation

**Proposed Owner:** Quality Assurance and Logistics  
**Timeline:** Within 7–30 days

Investigate the 11 consensus anomaly cases, beginning with the four high-priority orders. Prioritise Home & Kitchen quality checks, dispatch verification and root-cause analysis of delayed or incomplete deliveries.

**Expected Impact:** Earlier identification of recurring quality and delivery problems, reduced defects and fewer preventable fulfilment failures.

**Success Measure:** Review all 11 flagged cases and track reductions against the baseline defect rate of 0.56% and delayed-order rate of 29.09%.

### Priority 3 — Continuous Monitoring and Data Governance

**Proposed Owner:** Business Intelligence and Data Operations  
**Timeline:** Within 30–60 days

Establish recurring supplier scorecard reviews, maintain the 85% OTIF alert threshold and reconcile differences between purchase-order and monthly-summary datasets. Investigate dashboard initialization overhead and establish an authorised online publishing process.

**Expected Impact:** Improved reporting consistency, earlier detection of supplier deterioration and more reliable stakeholder access to performance insights.

**Success Measure:** Documented data reconciliation, recurring KPI reviews and report-opening performance below five seconds.

## 5. Final Delivery and Acceptance Status

The final Power BI dashboard includes supplier and category filters, three-level drill-down, OTIF threshold alerts, monthly trends and A/B/C supplier tiering.

Four of five client acceptance criteria are fully met. Warm refresh times are 0.562 and 0.230 seconds, while three manual report-opening trials average 7.92 seconds. The loading criterion therefore remains partly met.

The final PBIX and two-page dashboard PDF are prepared locally. Online publishing, independent peer review and formal client acceptance remain pending.

## 6. Strategic Conclusion

Prioritising supplier recovery, targeted quality investigations and continuous performance monitoring provides a practical roadmap towards improved supply chain reliability.

The expected impacts and timelines are proposed management targets, not guaranteed outcomes or measured post-implementation improvements.

---

**Prepared by Praveen Kumar M. | Data Analyst Intern**  
**Meesho Supply Chain — Supplier Performance Analytics**
