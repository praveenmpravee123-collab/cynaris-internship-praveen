# W11D4 – Metabase Self-Serve BI

## Project Overview

This project demonstrates self-service business intelligence using Metabase and PostgreSQL. An interactive retail sales dashboard was developed to enable stakeholders to explore business performance without writing SQL queries.

## Objectives

- Configure Metabase for self-service analytics.
- Integrate PostgreSQL as a data source.
- Validate source data against database records.
- Create interactive business visualizations.
- Implement dashboard-level filters.
- Export dashboard evidence for stakeholder reporting.

## Tools and Technologies

- Metabase
- PostgreSQL
- Python
- Pandas
- SQL
- Jupyter Notebook
- Docker
- VS Code
- WSL Ubuntu

## Dataset Overview

| Metric | Value |
|---|---:|
| Total Records | 2,000 |
| Unique Orders | 2,000 |
| Start Date | 2025-01-01 |
| End Date | 2025-12-31 |
| Total Quantity | 11,031 |

## Business KPIs

| KPI | Value |
|---|---:|
| Total Revenue | 67,815,572.20 |
| Total Cost | 50,759,440.01 |
| Total Profit | 17,056,132.19 |
| Profit Margin | 25.15% |
| Total Orders | 2,000 |

## Dashboard Components

The Retail Sales Performance Dashboard contains eight components:

1. Total Revenue – KPI Card
2. Total Profit – KPI Card
3. Monthly Revenue Trend – Line Chart
4. Category-wise Revenue – Bar Chart
5. Region-wise Revenue – Bar Chart
6. Category-wise Profit – Bar Chart
7. Regional Revenue Share – Donut Chart
8. Regional Sales Performance – Summary Table

## Interactive Filters

The dashboard includes three interactive filters:

- Region
- Category
- Order Date

These filters allow stakeholders to explore relevant business segments and time periods.

## Key Business Insights

- Electronics generated the highest revenue and profit among product categories.
- Furniture was the second-highest revenue-generating category.
- South was the leading region, contributing approximately 34.8% of total revenue.
- East contributed the lowest regional revenue share at approximately 13%.
- January recorded the highest monthly revenue.
- September recorded the lowest monthly revenue.
- Overall business profit margin was 25.15%.

## Regional Revenue Distribution

| Region | Revenue Share |
|---|---:|
| South | 34.8% |
| West | 27.0% |
| North | 25.2% |
| East | 13.0% |

## Data Validation

Source data was compared against PostgreSQL records to ensure accuracy and consistency.

| Validation Check | Status |
|---|---|
| Record Count | PASS |
| Unique Orders | PASS |
| Start Date | PASS |
| End Date | PASS |
| Total Quantity | PASS |
| Total Revenue | PASS |
| Total Cost | PASS |
| Total Profit | PASS |
| Profit Margin | PASS |

**Validation Result: 9/9 checks passed.**

## Project Structure

```text
W11D4-Metabase-Self-Serve-BI/
├── evidence/
│   ├── metabase_dashboard.png
│   └── metabase_dashboard.pdf
├── metabase_database_setup.ipynb
├── retail_sales_cleaned.csv
└── README.md
```

## Dashboard Preview

![Metabase Retail Sales Dashboard](evidence/metabase_dashboard.png)

## Dashboard Export

[View Dashboard PDF](evidence/metabase_dashboard.pdf)

## Local Dashboard Access

http://localhost:3000/dashboard/2-retail-sales-performance-dashboard

Note: The dashboard is hosted locally and requires the Metabase service and PostgreSQL database to be running. External users cannot access the localhost URL directly.

## Learning Outcomes

- PostgreSQL database integration with Metabase.
- Self-service analytics using the visual query builder.
- Business KPI calculation and visualization.
- Interactive dashboard development.
- Dashboard filter configuration and testing.
- Source-to-database validation.
- Dashboard evidence export and documentation.

## Conclusion

The project successfully demonstrates a self-service BI workflow using Metabase and PostgreSQL. The interactive dashboard enables stakeholders to analyze retail sales, monitor business KPIs, compare regional and category performance, and explore historical revenue trends.

## Author

**Praveen Kumar M**

Data Analyst Intern – Cynaris Solutions Pvt. Ltd.

**Week 11 | Day 4 | 3-Month Programme**
