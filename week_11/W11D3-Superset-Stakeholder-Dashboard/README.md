# W11D3 - Apache Superset Stakeholder Dashboard

## Project Overview

This project demonstrates the creation of an interactive retail sales
dashboard using Apache Superset for stakeholder reporting and
business decision-making.

## Objectives

- Create interactive business visualizations.
- Monitor retail sales revenue.
- Analyze product and category performance.
- Identify monthly revenue trends.
- Implement dashboard-level filters.
- Publish and export the stakeholder dashboard.

## Tools and Technologies

- Apache Superset
- Docker Desktop
- SQLite
- SQL
- Visual Studio Code

## Dataset

- Dataset: main.sales
- Products: 5
- Categories: 2
- Reporting Period: January to March 2026

### Dataset Columns

| Column | Description |
|---|---|
| id | Record identifier |
| sales_date | Sales transaction date |
| product | Product name |
| category | Product category |
| quantity | Quantity sold |
| price | Unit price |

## Dashboard Components

| Chart | Visualization Type |
|---|---|
| Total Sales Revenue | Big Number |
| Product-wise Revenue | Bar Chart |
| Monthly Revenue Trend | Line Chart |
| Category Revenue Distribution | Pie Chart |
| Product Performance Summary | Table |

## Key Business Metrics

| Metric | Value |
|---|---:|
| Total Sales Revenue | 150,100 |
| Total Quantity Sold | 16 |
| Electronics Revenue | 134,000 |
| Accessories Revenue | 16,100 |
| Electronics Revenue Share | 89.27% |
| Accessories Revenue Share | 10.73% |
| Highest Revenue Product | Laptop |
| Laptop Revenue | 110,000 |
| Highest Quantity Sold Product | Mouse |

## Revenue Calculation

Revenue is calculated using the following SQL metric:

```sql
SUM(quantity * price)
```

## Dashboard Filters

### Category Filter

- Electronics
- Accessories
- Multiple category selection enabled.
- Applied to all five dashboard charts.

### Sales Date Range Filter

- Supports custom date range selection.
- Enables time-based sales analysis.
- Applied to all five dashboard charts.

## Business Insights

- Electronics contributes approximately 89.27% of total revenue.
- Laptop is the highest revenue-generating product.
- Mouse has the highest quantity sold.
- Overall monthly revenue declines from January to March.
- Accessories revenue increases across the reporting period.
- Revenue is highly concentrated in the Electronics category.

## Business Recommendations

- Investigate the decline in monthly revenue.
- Maintain sufficient inventory for high-revenue products.
- Explore promotional opportunities for accessories.
- Reduce dependency on a single product category.
- Monitor sales performance regularly using dashboard filters.

## Validation Results

| Validation Check | Status |
|---|---|
| Dataset connectivity | PASS |
| Revenue calculation | PASS |
| All five charts created | PASS |
| Dashboard layout | PASS |
| Electronics filter | PASS |
| Accessories filter | PASS |
| Date range filter | PASS |
| Dashboard publication | PASS |
| Dashboard screenshot | PASS |
| Dashboard export | PASS |

## Dashboard Preview

![Stakeholder Dashboard](evidence/stakeholder_dashboard.png)

## Project Structure

## Project Structure

```text
W11D3-Superset-Stakeholder-Dashboard/
├── evidence/
│   ├── stakeholder_dashboard.png
│   └── retail_sales_dashboard_export.zip
└── README.md
```

## Dashboard Export

The ZIP file contains the exported Apache Superset dashboard
configuration and associated chart and dataset metadata.

The underlying SQLite database is not included in the export.

## Conclusion

Successfully developed, tested, and published an interactive retail
sales stakeholder dashboard using Apache Superset. The dashboard
supports revenue monitoring, product performance analysis,
category comparisons, and interactive filtering.

## Author

Praveen Kumar M

Data Analyst Intern
