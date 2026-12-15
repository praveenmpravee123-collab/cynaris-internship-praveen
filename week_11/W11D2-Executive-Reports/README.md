# W11D2 – Building Executive Reports

## Project Overview

This project demonstrates automated executive report generation
using Python, Pandas, Plotly, Kaleido, and python-pptx.

The objective is to transform retail sales data into a professional
eight-slide PowerPoint presentation containing business KPIs,
visualizations, executive insights, and actionable recommendations.

## Internship Details

- Intern: Praveen Kumar M
- Organization: Cynaris Solutions Pvt. Ltd.
- Role: Data Analyst Intern
- Programme: 3-Month Programme
- Week: 11
- Day: 2
- Date: 15 December 2026

## Technologies Used

- Python 3.14.4
- Pandas 3.1.2
- NumPy 2.5.5
- Plotly 7.2.0
- python-pptx 1.0.2
- Kaleido 1.5.2
- Pillow 13.0.0
- Jupyter Notebook
- VS Code
- WSL Ubuntu

## Dataset Information

- Dataset: retail_sales_cleaned.csv
- Source: W11D1 Data Storytelling Project
- Data Type: Synthetic Retail Sales Data
- Total Records: 2,000
- Total Columns: 14
- Missing Values: 0
- Duplicate Rows: 0
- Reporting Period: January to December 2025

## Project Structure

```text
W11D2-Executive-Reports/
├── data/
│   └── retail_sales_cleaned.csv
├── charts/
│   ├── monthly_revenue_trends.png
│   ├── category_revenue.png
│   ├── regional_performance.png
│   ├── quarterly_performance.png
│   └── customer_segment_performance.png
├── reports/
│   └── Retail_Executive_Report_2025.pptx
├── executive_reports.ipynb
└── README.md
```

## Project Workflow

1. Configure and validate the Python environment.
2. Load and inspect the retail sales dataset.
3. Perform data quality validation.
4. Calculate executive business KPIs.
5. Aggregate business performance metrics.
6. Create interactive Plotly visualizations.
7. Export high-resolution PNG charts using Kaleido.
8. Generate an automated PowerPoint presentation.
9. Perform automated report validation.
10. Review the exported report visually.

## Executive KPI Summary

| KPI | Value |
|---|---:|
| Total Revenue | 67,815,572.20 |
| Total Cost | 50,759,440.01 |
| Total Profit | 17,056,132.19 |
| Total Orders | 2,000 |
| Total Quantity Sold | 11,031 |
| Profit Margin | 25.15% |
| Average Order Value | 33,907.79 |
| Average Profit per Order | 8,528.07 |
| Average Discount | 9.99% |

## Visualizations

The project includes five interactive Plotly visualizations:

1. Monthly Revenue and Profit Trends
2. Category Revenue Contribution
3. Regional Revenue Performance
4. Quarterly Revenue and Profit Performance
5. Customer Segment Revenue and Profit

All five charts were exported as high-resolution PNG images
with dimensions of 2400 x 1300 pixels.

## Executive PowerPoint Report

The automated report contains eight slides:

1. Cover Page
2. Executive Summary
3. Monthly Revenue Trends
4. Category Performance
5. Regional Performance
6. Quarterly Performance
7. Customer Segment Analysis
8. Business Insights and Recommendations

### Report Features

- Professional corporate design
- Widescreen 16:9 layout
- Consistent navy, blue, and teal color palette
- Executive KPI cards
- Five embedded chart images
- Data-driven business insights
- Actionable recommendations
- Consistent slide numbering and footers
- Automated report generation

## Key Business Findings

- January recorded the highest revenue at 6.65 million.
- September recorded the lowest revenue at 4.67 million.
- Electronics contributed 54.05% of total revenue.
- South was the leading region with 34.79% of revenue.
- East recorded the lowest regional revenue.
- Q1 generated the highest quarterly revenue.
- Q3 achieved the highest profit margin of 25.98%.
- Q4 revenue recovered by 10.97% compared with Q3.
- Corporate customers generated the highest revenue.
- Small Business customers generated the highest profit.

## Business Recommendations

- Maintain Electronics performance while diversifying revenue.
- Investigate growth opportunities in the East region.
- Investigate the September revenue decline.
- Evaluate Small Business customer retention initiatives.
- Monitor discounts, costs, and quarterly profitability.

## Environment Setup

The project was developed using the existing WSL Ubuntu
Python environment:

```bash
source ~/.prophet_env/bin/activate
```

Install the required Python packages:

```bash
python -m pip install pandas numpy plotly python-pptx kaleido Pillow
```

Install Chrome for Plotly image export:

```bash
plotly_get_chrome
```

For the Ubuntu environment used in this project, the following
missing system dependencies were installed:

```bash
sudo apt update
sudo apt install -y libnspr4 libnss3 libasound2t64
```

Package names may differ across Linux distributions.

## Challenges and Solutions

### Kaleido Chrome Dependency

Problem:
Plotly PNG export failed because a compatible Chrome
installation was unavailable inside WSL Ubuntu.

Solution:
Installed Chrome using plotly_get_chrome.

### Missing Linux System Libraries

Problem:
Chrome closed immediately after startup because required
Linux shared libraries were missing.

Solution:
Identified missing dependencies using ldd and installed
libnspr4, libnss3, and libasound2t64.

Result:
Plotly PNG export completed successfully without changing
the Python kernel.

## Testing and Validation

| Validation Category | Result |
|---|---|
| Environment Verification | PASS |
| Data Quality Checks | 16/16 PASS |
| Performance Aggregation | 5/5 PASS |
| Interactive Chart Generation | 5/5 PASS |
| PNG Chart Export | 5/5 PASS |
| PowerPoint Generation | 8 Slides |
| PowerPoint Report Validation | 17/17 PASS |
| PDF Visual Inspection | 8/8 PASS |

All automated data quality and PowerPoint report validation
checks passed successfully.

## Final Deliverables

- Jupyter Notebook
- Cleaned Retail Sales Dataset
- Five High-Resolution PNG Charts
- Eight-Slide Executive PowerPoint Report
- Project Documentation

## How to Run

1. Open the project folder in VS Code.
2. Select the configured Python environment.
3. Open executive_reports.ipynb.
4. Ensure the data, charts, and reports folders exist.
5. Run the notebook cells sequentially.
6. Open the generated PowerPoint file inside the reports folder.

## Limitations

- The dataset is synthetic and intended for educational purposes.
- Currency is not explicitly defined in the source dataset.
- PowerPoint charts are embedded as static PNG images.
- Interactive charts are available within the Jupyter Notebook.
- Business recommendations require real-world validation before
  implementation.

## Future Improvements

- Automated PDF report generation
- Dynamic reporting period selection
- Scheduled executive report generation
- Interactive HTML report export
- Integration with live business databases
- Customizable corporate presentation templates

## Conclusion

The project successfully demonstrates an end-to-end automated
executive reporting workflow using Python, Plotly, and python-pptx.

The final presentation converts raw business data into clear
visual insights, executive KPIs, and actionable recommendations,
supported by automated validation and visual inspection.