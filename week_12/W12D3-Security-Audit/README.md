
# W12D3 - Security Audit on Data Platform

## Project Information

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Intern:** Praveen Kumar M
- **Role:** Data Analyst Intern
- **Programme:** 3-Month Programme
- **Week:** 12
- **Day:** 3
- **Date:** 23 December 2026
- **Project:** Full AI Data Platform
- **Task:** Security Audit on Data Platform

## 1. Project Overview

This project demonstrates a structured security audit of a
simulated AI data platform. The audit evaluates authentication,
authorization, database security, sensitive data protection,
API security, and audit logging.

The project also includes automated security testing,
a consolidated security scorecard, an illustrative production
risk register, visualizations, and a final PDF audit report.

## 2. Objectives

- Validate the execution environment and required dependencies.
- Implement secure password hashing and authentication.
- Enforce Role-Based Access Control (RBAC).
- Prevent SQL injection using parameterized queries.
- Protect sensitive information through data masking.
- Validate API authentication and authorization.
- Implement structured security audit logging.
- Consolidate security test results.
- Assess potential production security risks.
- Generate audit evidence and remediation recommendations.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14.4 | Security implementation |
| WSL Ubuntu | Execution environment |
| Jupyter Notebook | Implementation and testing |
| Pandas | Audit analysis and reporting |
| NumPy | Numerical processing |
| SQLite | Isolated database security testing |
| FastAPI | Protected API endpoints |
| Pydantic | API input validation |
| HTTPX | Local API testing support |
| Hashlib | Password hashing |
| HMAC | Constant-time hash comparison |
| Secrets | Secure random salts and temporary API keys |
| Logging | Structured audit events |
| Matplotlib | Visualizations and PDF reporting |

## 4. Implemented Security Controls

### 4.1 Authentication and Password Hashing

- PBKDF2-HMAC-SHA256 hashing algorithm.
- 600,000 hashing iterations.
- Unique 32-byte random salts.
- 256-bit password hashes.
- Constant-time password hash comparison.
- Invalid credential rejection.
- No plaintext passwords stored in the user records.

### 4.2 Role-Based Access Control

Three demonstration roles were implemented:

| Permission | Admin | Analyst | Viewer |
|---|---|---|---|
| Read Data | Allowed | Allowed | Allowed |
| Analyse Data | Allowed | Allowed | Denied |
| Export Data | Allowed | Allowed | Denied |
| Write Data | Allowed | Denied | Denied |
| Delete Data | Allowed | Denied | Denied |
| Manage Users | Allowed | Denied | Denied |
| View Audit Logs | Allowed | Denied | Denied |

The authorization model follows the principle of least privilege.

### 4.3 SQL Injection Prevention

- Parameterized SQL queries.
- Isolated in-memory SQLite database.
- Safe handling of unexpected input.
- Legitimate apostrophe handling.
- Database record integrity validation.
- Original database records preserved.

### 4.4 Sensitive Data Masking

Five sensitive fields were protected:

- Email addresses.
- Phone numbers.
- Aadhaar numbers.
- PAN numbers.
- Salary information.

Invalid and missing identifier values were safely redacted.
The original synthetic dataset remained unchanged.

### 4.5 API Security

- Randomly generated temporary API keys.
- Protected API endpoints.
- Role-based authorization.
- Pydantic input validation.
- Unauthorized access rejection.
- Forbidden operation rejection.
- Masked data responses.
- Disabled public API documentation endpoints.

| HTTP Status | Meaning |
|---|---|
| 200 | Successful request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource not found |
| 422 | Input validation failure |

The employee write endpoint demonstrates request validation
and authorization without modifying a persistent database.

### 4.6 Audit Logging

Structured audit events contain:

- Unique event ID.
- UTC timestamp.
- Actor role.
- HTTP method.
- Requested resource.
- HTTP status code.
- Request outcome.

The controlled logging tests verified that passwords,
temporary API keys, and tested raw sensitive identifiers
were excluded from the generated audit events.

## 5. Consolidated Security Scorecard

| Security Module | Total Checks | Passed | Failed | Status |
|---|---:|---:|---:|---|
| Environment Validation | 16 | 16 | 0 | PASS |
| Authentication and Password Hashing | 10 | 10 | 0 | PASS |
| Role-Based Access Control | 18 | 18 | 0 | PASS |
| SQL Injection Prevention | 13 | 13 | 0 | PASS |
| Sensitive Data Masking | 15 | 15 | 0 | PASS |
| API Security Validation | 21 | 21 | 0 | PASS |
| Audit Logging | 14 | 14 | 0 | PASS |
| **Total** | **107** | **107** | **0** | **PASS** |

### Overall Results

- Security Modules: 7
- Environment Checks: 16
- Security Tests: 91
- Total Checks: 107
- Passed Checks: 107
- Failed Checks: 0
- Overall Pass Rate: 100%
- Test Suite Status: PASS
- Production Readiness: NOT APPROVED

## 6. Audit Event Analysis

| Event Outcome | Count |
|---|---:|
| Successful | 5 |
| Denied | 5 |
| Rejected | 2 |
| **Total** | **12** |

All 12 controlled API requests were recorded successfully.

## 7. Production Risk Assessment

Risk Score = Likelihood x Impact

Both likelihood and impact are measured on a scale of 1 to 5.

| Risk Score | Severity |
|---|---|
| 20-25 | Critical |
| 12-19 | High |
| 6-11 | Medium |
| 1-5 | Low |

### Risk Register

| Risk ID | Potential Risk | Score | Severity |
|---|---|---:|---|
| R001 | Unencrypted network communication | 20 | Critical |
| R002 | Brute-force authentication attempts | 16 | High |
| R003 | API key leakage or misuse | 15 | High |
| R004 | Audit log loss or tampering | 15 | High |
| R005 | Sensitive data exposure at rest | 15 | High |
| R006 | Vulnerable software dependencies | 12 | High |
| R008 | Hardcoded demonstration credentials | 12 | High |
| R007 | Insufficient user-level audit attribution | 9 | Medium |

### Risk Distribution

- Critical Risks: 1
- High Risks: 6
- Medium Risks: 1
- Low Risks: 0
- Total Potential Risks: 8

The risk scores are illustrative estimates and do not represent
verified vulnerabilities in a live production environment.

## 8. Remediation Recommendations

1. Enforce HTTPS and TLS for network communication.
2. Implement authentication rate limiting and account protection.
3. Use secure secret management and API key rotation.
4. Implement persistent, tamper-resistant audit logging.
5. Enable encryption at rest and appropriate access controls.
6. Perform automated dependency vulnerability scanning.
7. Remove hardcoded demonstration credentials before deployment.
8. Implement individual user-level audit attribution.

## 9. Security Visualizations

### Security Checks by Module

![Security Checks](outputs/security_checks_by_module.png)

### Risk Severity Distribution

![Risk Severity](outputs/risk_severity_distribution.png)

### Audit Event Distribution

![Audit Events](outputs/audit_event_distribution.png)

### Production Risk Scores

![Risk Scores](outputs/production_risk_scores.png)

## 10. Project Structure

```text
W12D3-Security-Audit/
|
|-- security_audit.ipynb
|-- README.md
|
|-- outputs/
    |-- environment_validation.csv
    |-- authentication_audit.csv
    |-- rbac_permission_matrix.csv
    |-- rbac_security_audit.csv
    |-- sql_security_audit.csv
    |-- masked_employee_data.csv
    |-- data_masking_audit.csv
    |-- api_security_audit.csv
    |-- audit_logging_validation.csv
    |-- security_audit_logs.csv
    |-- security_scorecard.csv
    |-- consolidated_security_tests.csv
    |-- security_risk_register.csv
    |-- security_audit_logs.json
    |-- security_checks_by_module.png
    |-- risk_severity_distribution.png
    |-- audit_event_distribution.png
    |-- production_risk_scores.png
    |-- W12D3_Security_Audit_Report.pdf
```

## 11. Generated Deliverables

| Deliverable | Count |
|---|---:|
| CSV Reports | 13 |
| JSON Audit Logs | 1 |
| PNG Visualizations | 4 |
| PDF Audit Report | 1 |
| **Total Exported Files** | **19** |

### Final Audit Report

- Report: W12D3_Security_Audit_Report.pdf
- Pages Generated: 9
- File Size: 231.66 KB
- Basic PDF Validation: PASS

[View Security Audit Report](outputs/W12D3_Security_Audit_Report.pdf)

## 12. Execution Instructions

1. Open the project folder in Visual Studio Code.
2. Open the WSL Ubuntu environment.
3. Activate the existing Python virtual environment.

```bash
source ~/.prophet_env/bin/activate
```

4. Ensure the required dependencies are installed.

```bash
python -m pip install pandas numpy matplotlib seaborn duckdb sqlalchemy fastapi pydantic httpx
```

5. Open `security_audit.ipynb`.
6. Select the `.prophet_env` Python kernel.
7. Ensure the `outputs` folder exists.
8. Execute all notebook cells sequentially.
9. Review the security test results.
10. Verify the generated reports and visualizations.

## 13. Scope and Limitations

- All employee records and credentials are synthetic.
- Testing was performed in an isolated local environment.
- API keys are temporary and intended for demonstration only.
- Audit logging initially uses in-memory storage.
- Exported audit logs are not tamper-resistant.
- Data masking is not equivalent to encryption.
- Dependency availability checks are not vulnerability scans.
- Risk scores are illustrative estimates.
- Production penetration testing was not performed.
- A 100% test pass rate does not guarantee complete security.
- Production deployment requires additional security controls
  and independent validation.

## 14. Conclusion

The demonstration security audit successfully completed
107 checks across seven audit modules with zero failed checks.

Authentication, authorization, parameterized queries,
sensitive data masking, API access controls, and audit logging
performed as expected within the defined testing scope.

The project generated 19 evidence files, including a nine-page
security audit report and an illustrative risk register.

Additional production security controls and independent
validation are required before deployment.

**Test Suite Status: PASS**

**Production Readiness: NOT APPROVED**

---

**Prepared by:** Praveen Kumar M

**Role:** Data Analyst Intern

**Organization:** Cynaris Solutions Pvt. Ltd.

**Date:** 23 December 2026
