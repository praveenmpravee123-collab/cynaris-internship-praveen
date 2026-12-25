# W11D5 - Stakeholder Report: 5 Business Insights

## Project Information

- Author: Praveen Kumar M
- Organization: Cynaris Solutions Pvt. Ltd.
- Role: Data Analyst Intern
- Programme: 3-Month Internship
- Week: 11
- Day: 5
- Date: 18 December 2026

## Project Objective

Develop a professional stakeholder report containing five
data-driven business insights, supporting visualizations,
business impacts, actionable recommendations and success metrics.

## Dataset Overview

- Dataset: Synthetic Retail Sales Dataset
- Source: W11D1 Data Storytelling Project
- Total Records: 2,000
- Total Columns: 14
- Reporting Period: January to December 2025
- Missing Values: 0
- Duplicate Records: 0

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Matplotlib PdfPages
- VS Code
- WSL Ubuntu

## Project Workflow

1. Import required libraries.
2. Load the cleaned retail sales dataset.
3. Perform eight data validation checks.
4. Calculate seven business KPIs.
5. Analyze five business performance areas.
6. Generate actionable business insights.
7. Create five professional visualizations.
8. Export charts and analytical reports.
9. Generate a seven-page stakeholder PDF report.
10. Perform technical and visual validation.

## Business KPI Summary

| Metric | Value |
|---|---:|
| Total Revenue | 67,815,572.20 |
| Total Profit | 17,056,132.19 |
| Total Cost | 50,759,440.01 |
| Total Orders | 2,000 |
| Total Units Sold | 11,031 |
| Profit Margin | 25.15% |
| Average Order Value | 33,907.79 |

## Five Business Insights

### 1. Regional Performance

South contributes 34.79% of total revenue.
East contributes 12.95% while achieving the highest
regional profit margin of 25.82%.

Recommendation: Test targeted marketing and distribution
expansion in the East region.

### 2. Product Category Performance

Electronics and Furniture collectively contribute
89.99% of total revenue.

Recommendation: Maintain inventory availability and
test product diversification strategies.

### 3. Monthly Revenue Trends

January recorded the highest revenue of 6.65M,
while September recorded the lowest revenue of 4.67M.

Recommendation: Investigate low-performing months
and test targeted promotional campaigns.

### 4. Customer Segment Performance

Small Business customers achieve the highest profit
margin of 25.65% and average order value of 34,350.01.

Recommendation: Test targeted retention programs
and business-specific offers.

### 5. Discount and Profitability

Profit margin decreases from 32.35% at zero discount
to 15.98% at a 20% discount.

Recommendation: Test controlled discounts between
5% and 10% and monitor incremental profit.

## Visualizations

- Regional Revenue Performance
- Product Category Revenue Share
- Monthly Revenue Trends
- Customer Segment Profitability
- Discount vs Profit Margin

## Project Structure

```text
W11D5-Stakeholder-Report/
|-- stakeholder_report.ipynb
|-- README.md
|-- outputs/
    |-- business_kpi_summary.csv
    |-- business_insights.csv
    |-- data_validation_report.csv
    |-- regional_performance.csv
    |-- category_performance.csv
    |-- monthly_performance.csv
    |-- customer_segment_performance.csv
    |-- discount_performance.csv
    |-- regional_performance.png
    |-- category_revenue_share.png
    |-- monthly_revenue_trends.png
    |-- customer_segment_profitability.png
    |-- discount_profitability.png
    |-- Stakeholder_Report_2025.pdf
```

## Stakeholder Report

The final seven-page report includes:

1. Executive Summary
2. Regional Performance
3. Product Category Performance
4. Monthly Revenue Trends
5. Customer Segment Performance
6. Discount and Profitability
7. Conclusion and Action Plan

[View Stakeholder Report](outputs/Stakeholder_Report_2025.pdf)

## Validation Results

| Validation | Result |
|---|---|
| Data Quality Checks | 8/8 PASS |
| Business KPIs | 7 Calculated |
| Business Insights | 5/5 PASS |
| Visualizations | 5/5 PASS |
| CSV Exports | 8/8 PASS |
| PDF Generation | PASS |
| PDF Visual Review | PASS |
| Total Output Files | 14 |

A minor spacing issue was observed between two pie chart
percentage labels. No major clipping or text overlap
was identified during the PDF visual review.

## How to Run

1. Open the project in VS Code.
2. Select the configured Python Jupyter kernel.
3. Ensure the W11D1 Data Storytelling dataset is available.
4. Ensure the outputs directory exists.
5. Open stakeholder_report.ipynb.
6. Run all notebook cells sequentially.
7. Review the generated files in the outputs directory.

## Analysis Limitations

- The dataset is synthetic.
- Analysis covers only one year.
- Observed relationships do not establish causation.
- Customer retention requires customer-level identifiers.
- Seasonality requires multiple years of data.
- Recommendations require further business validation.

## Business Value

This project demonstrates the ability to transform
retail sales data into meaningful business insights
and communicate analytical findings through professional
stakeholder reporting.

## Conclusion

Successfully analyzed 2,000 retail orders, calculated
seven business KPIs, generated five actionable business
insights, created five visualizations and delivered
a seven-page stakeholder report.

All technical validation checks passed successfully.

## Project Status

Practical Work and Documentation: Completed