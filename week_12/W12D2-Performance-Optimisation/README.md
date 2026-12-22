
# W12D2 – Performance Optimisation

## DuckDB + Query Caching

**Author:** Praveen Kumar M  
**Programme:** 3-Month Data Analyst Internship  
**Organisation:** Cynaris Solutions Pvt. Ltd.  
**Date:** 22-12-2026  
**Status:** Completed – PASS

---

## 1. Project Overview

This project demonstrates analytical query performance optimisation using DuckDB, Pandas and application-level query caching on a synthetic sales dataset containing 100,000 records.

The project evaluates SQL execution performance, compares equivalent analytical operations and measures the benefits of caching repeated query results.

## 2. Objectives

- Load a large CSV dataset directly into DuckDB.
- Execute five business analytical SQL queries.
- Benchmark DuckDB against Pandas using three equivalent queries.
- Develop a reusable SQL-to-Pandas DataFrame function.
- Implement query result caching.
- Validate cache reliability and result consistency.
- Generate performance reports and visualisations.

## 3. Technology Stack

| Technology | Version |
|---|---|
| Python | 3.14.4 |
| Pandas | 3.1.2 |
| NumPy | 2.5.5 |
| DuckDB | 2.0.1 |
| Matplotlib | 3.11.2 |
| Environment | WSL Ubuntu |
| Development Tool | VS Code / Jupyter Notebook |

## 4. Dataset Overview

| Metric | Value |
|---|---:|
| Dataset Type | Synthetic Sales |
| Total Records | 100,000 |
| Total Columns | 10 |
| Missing Values | 0 |
| Duplicate Rows | 0 |
| CSV Size | 7.19 MB |
| Total Revenue | INR 23,695,710,161.54 |
| Total Profit | INR 6,526,348,892.77 |

## 5. Analytical SQL Queries

1. Overall Business KPIs
2. Region Wise Performance
3. Category Wise Performance
4. Monthly Revenue Trend
5. Top 10 High Value Orders

All five analytical queries were executed successfully.

- CSV loading time: 0.160841 seconds
- Total analytical query execution time: 0.044786 seconds
- Query validation: 5/5 PASS

## 6. DuckDB vs Pandas Benchmark

The benchmark uses ten repetitions per query, warm-up execution, alternating execution order and median execution time.

Data loading time is excluded from the comparison.

| Query | DuckDB (ms) | Pandas (ms) | Speedup | Winner |
|---|---:|---:|---:|---|
| Region Wise Performance | 5.078 | 8.264 | 1.63x | DuckDB |
| Category Wise Performance | 6.061 | 8.466 | 1.40x | DuckDB |
| Monthly Revenue Trend | 7.736 | 37.107 | 4.80x | DuckDB |

### Benchmark Findings

- DuckDB won all three benchmark queries.
- Average speedup: 2.61x.
- Average execution time reduction: 48.70%.
- Maximum execution time reduction: 79.15%.
- All benchmark results matched the equivalent Pandas results.

![Execution Time Comparison](outputs/execution_time_comparison.png)

![DuckDB Speedup](outputs/duckdb_speedup.png)

## 7. SQL-to-Pandas DataFrame Function

A reusable Python function was developed to execute DuckDB SQL queries and return Pandas DataFrames with execution timing.

Features:

- SQL query execution
- Parameterised queries
- Input validation
- Execution time measurement
- Pandas DataFrame integration

Function validation: 4/4 tests passed.

## 8. Query Caching Implementation

An application-level in-memory caching mechanism was implemented using Python dictionaries and SHA-256 cache keys.

Cache keys include the SQL query and its parameters.

The implementation supports:

- Cache HIT and MISS detection
- Cached DataFrame retrieval
- Parameter isolation
- DataFrame copy protection
- Manual cache invalidation
- Cache statistics tracking

### Cache Performance

| Query | Cache MISS (ms) | Cache HIT (ms) | Speedup |
|---|---:|---:|---:|
| Overall Business KPIs | 4.5388 | 0.0589 | 77.07x |
| Region Wise Performance | 6.2248 | 0.0608 | 102.41x |
| Category Wise Performance | 6.1108 | 0.0435 | 140.39x |
| Monthly Revenue Trend | 6.7840 | 0.0357 | 190.18x |
| Top 10 High Value Orders | 4.8185 | 0.0372 | 129.37x |

### Cache Statistics

| Metric | Result |
|---|---:|
| Total Requests | 55 |
| Cache Hits | 50 |
| Cache Misses | 5 |
| Cached Queries | 5 |
| Cache Hit Rate | 90.91% |
| Average Speedup | 127.88x |
| Maximum Speedup | 190.18x |

![Cache Performance Comparison](outputs/cache_performance_comparison.png)

![Cache Speedup](outputs/cache_speedup.png)

## 9. Cache Reliability Testing

| Test | Status |
|---|---|
| Parameter Isolation | PASS |
| Parameterised Cache HIT | PASS |
| Cached DataFrame Protection | PASS |
| Manual Cache Invalidation | PASS |
| Invalid Query Handling | PASS |

Total reliability tests passed: 5/5.

## 10. Project Structure

```text
W12D2-Performance-Optimisation/
├── data/
│   └── sales_100k.csv
├── outputs/
│   ├── execution_time_comparison.png
│   ├── duckdb_speedup.png
│   ├── benchmark_results.csv
│   ├── query_execution_times.csv
│   ├── sql_function_validation.csv
│   ├── cache_benchmark_results.csv
│   ├── cache_performance_comparison.png
│   ├── cache_speedup.png
│   ├── cache_statistics.csv
│   ├── cache_reliability_tests.csv
│   ├── final_validation_report.csv
│   └── project_summary.txt
├── performance_optimisation.ipynb
└── README.md
```

## 11. How to Run

1. Open the project folder in VS Code.
2. Ensure the required Python libraries are installed.
3. Select the appropriate Python kernel.
4. Open `performance_optimisation.ipynb`.
5. Execute all code cells sequentially.
6. Review the generated reports and charts in the `outputs` folder.

Required dependencies:

```bash
python -m pip install pandas numpy duckdb matplotlib
```

## 12. Limitations

- Benchmark results are specific to the dataset, implementation and execution environment.
- Data loading time is excluded from the engine comparison.
- Cache hit rate reflects the controlled repeated-query workload.
- Cache invalidation must be performed manually when underlying data changes.
- Production caching requires TTL, memory limits and automatic invalidation.

## 13. Future Enhancements

- Implement TTL-based cache expiration.
- Introduce LRU cache eviction.
- Benchmark larger datasets.
- Evaluate Parquet-based analytical workloads.
- Implement automated cache invalidation.
- Integrate performance monitoring into analytical APIs.

## 14. Final Validation

| Metric | Result |
|---|---|
| Final Validation Checks | 13/13 PASS |
| Analytical Queries | 5/5 PASS |
| Benchmark Result Validation | 3/3 PASS |
| SQL Function Tests | 4/4 PASS |
| Cache Reliability Tests | 5/5 PASS |
| Generated Output Files | 12 |
| Project Status | PASS |

## 15. Conclusion

DuckDB demonstrated faster analytical query execution than Pandas across all three tested workloads.

Application-level query caching further reduced repeated-query execution latency, achieving an average speedup of 127.88x and a maximum speedup of 190.18x under the controlled benchmark conditions.

The project successfully demonstrates analytical performance optimisation, reusable SQL integration, query caching and reliability validation.

---

**Developed by Praveen Kumar M**

**Cynaris Solutions Pvt. Ltd. – Data Analyst Internship**
