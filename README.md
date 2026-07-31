# Banking Analytics Project

A comprehensive Python-based banking analytics system that calculates key operational, customer, loan portfolio, and risk/compliance metrics for financial institutions.

## Project Overview

This project demonstrates practical data analysis skills by building a complete analytics pipeline for banking operations. It processes synthetic banking datasets and generates actionable insights across four major business domains:

1. **Transaction & Processing Analytics** — Error rates, processing times, channel performance
2. **Customer & Account Analytics** — Retention rates, customer lifetime value, account metrics
3. **Loan Portfolio Analytics** — Approval rates, default rates, interest income, loan distribution
4. **Risk & Compliance Analytics** — Fraud detection, chargeback rates, compliance violations

## Project Structure

```
banking-analytics/
├── files/                          # Raw data directory
│   ├── customers.csv              # Customer profiles and status
│   ├── accounts.csv               # Account balances and metadata
│   ├── transactions.csv           # Transaction records with processing details
│   ├── loans.csv                  # Loan applications and approval status
│   └── loan_performance.csv       # Payment history and default tracking
├── charts/                         # Generated visualization outputs
│   ├── 1_error_rate_by_channel.png
│   ├── 2_customer_retention.png
│   ├── 3_loan_status_distribution.png
│   ├── 4_loan_payment_performance.png
│   ├── 5_clv_by_account_type.png
│   ├── 6_loan_distribution_by_type.png
│   └── 7_transaction_volume_by_channel.png
├── banking_analysis.py            # Main analysis script
├── banking_visualizations.py      # Matplotlib visualization script
├── analysis_output.txt            # Generated metrics report
├── README.md                       # Project documentation
└── .gitignore                      # Git ignore rules
```

## Key Metrics Calculated

### Transaction & Processing Analytics
- **Error Rate**: Percentage of transactions with processing errors
- **Average Processing Time**: Mean time to complete transactions (minutes)
- **Fraud Detection Rate**: Percentage of flagged fraud attempts
- **Channel Performance**: Transaction volume and error rates by channel (ATM, Online, Mobile, Branch)

### Customer & Account Analytics
- **Retention Rate**: Percentage of active vs. inactive customers
- **Customer Lifetime Value (CLV)**: Total assets per customer
- **Account Balance Trends**: Average balance by account type
- **Monthly Fee Revenue**: Recurring revenue from account fees

### Loan Portfolio Analytics
- **Approval Rate**: Percentage of applications approved
- **Default Rate**: Percentage of defaulted loan payments
- **Late Payment Rate**: Percentage of payments made after due date
- **Average Approval Time**: Days from application to decision
- **Annual Interest Income**: Revenue from active loans
- **Loan Distribution**: Count and total amount by loan type (Personal, Auto, Mortgage)

### Risk & Compliance Analytics
- **Fraud Detection Rate**: Transactions flagged for fraud investigation
- **Chargeback Rate**: Disputed transactions as percentage of loans
- **Compliance Violation Rate**: Processing errors indicating compliance issues
- **Risk Score**: Weighted metric combining fraud, default, late payment, and error rates

## Running the Project

### Prerequisites
- Python 3.7+
- matplotlib (for visualizations)

### Installation
```bash
# Install matplotlib if not already installed
pip install matplotlib
```

### Execute Analysis
```bash
# Run the main analysis script
python banking_analysis.py

# Run the visualization script
python banking_visualizations.py
```

### Output Files
- **analysis_output.txt** — Comprehensive metrics report
- **charts/1-7_*.png** — Seven visualization charts

## Data Files

All data is synthetic and generated for educational purposes.

### customers.csv
| Field | Type | Description |
|-------|------|-------------|
| customer_id | String | Unique customer identifier |
| name | String | Customer full name |
| email | String | Customer email address |
| account_open_date | Date | Account opening date |
| account_type | String | Account type (Checking, Savings, Premium) |
| status | String | Account status (Active, Inactive) |
| acquisition_channel | String | How customer was acquired (Branch, Online, Referral) |

### accounts.csv
| Field | Type | Description |
|-------|------|-------------|
| account_id | String | Unique account identifier |
| customer_id | String | Associated customer ID |
| account_type | String | Account type |
| balance | Float | Current account balance ($) |
| monthly_fee | Float | Monthly maintenance fee ($) |
| opened_date | Date | Account opening date |
| status | String | Account status (Active, Closed) |

### transactions.csv
| Field | Type | Description |
|-------|------|-------------|
| transaction_id | String | Unique transaction ID |
| account_id | String | Associated account ID |
| transaction_type | String | Type (Deposit, Withdrawal, Transfer) |
| amount | Float | Transaction amount ($) |
| channel | String | Channel used (ATM, Branch, Online, Mobile) |
| date | Date | Transaction date |
| processing_time_minutes | Integer | Time to complete (minutes) |
| error_status | String | Error status (Clean, Error) |
| fraud_flag | String | Fraud indicator (Yes, No) |

### loans.csv
| Field | Type | Description |
|-------|------|-------------|
| loan_id | String | Unique loan identifier |
| customer_id | String | Associated customer ID |
| loan_type | String | Loan type (Personal, Auto, Mortgage) |
| loan_amount | Float | Loan amount ($) |
| interest_rate | Float | Annual interest rate (%) |
| approval_date | Date | Approval decision date |
| loan_status | String | Status (Active, Denied, Pending) |
| months_to_approval | Integer | Days from application to decision |

### loan_performance.csv
| Field | Type | Description |
|-------|------|-------------|
| loan_id | String | Associated loan ID |
| payment_date | Date | Scheduled payment date |
| expected_payment | Float | Expected payment amount ($) |
| actual_payment | Float | Amount actually paid ($) |
| payment_status | String | Status (Paid, Late, Defaulted) |
| days_late | Integer | Days past due date (0 if on-time) |

## Visualizations

The project generates 7 professional charts:

1. **Error Rate by Channel** — Bar chart showing processing error rates for each transaction channel
2. **Customer Retention** — Pie chart showing active vs. inactive customer split
3. **Loan Status Distribution** — Pie chart of approved, denied, and pending loans
4. **Payment Performance** — Bar chart of on-time, late, and defaulted payments
5. **Customer Lifetime Value by Type** — Bar chart of total assets by account type
6. **Loan Distribution by Type** — Bar chart of personal, auto, and mortgage loans
7. **Transaction Volume by Channel** — Bar chart of transaction counts by channel

## Code Style

This project uses a beginner-friendly Python approach:
- Manual CSV parsing with line splitting and casting
- Dictionary-based data storage for flexibility
- Explicit conditional checks and type conversions
- Inline comments explaining every major step
- File handle naming convention (`fhandle`)
- Progress print statements to narrate script execution

## Sample Insights

Example metrics from generated analysis:
- **Transaction Error Rate**: ~6% (typically 0-2% is healthy)
- **Customer Retention**: 90% active customers (excellent)
- **Loan Approval Rate**: 95% of applications approved
- **Default Rate**: ~4% of payments defaulted (concerning trend)
- **Risk Score**: 15.2/100 (moderate risk level)

## Portfolio Value

This project demonstrates:
- ✅ Data pipeline development (CSV loading, parsing, validation)
- ✅ Multi-metric analysis (calculating 20+ financial KPIs)
- ✅ Data visualization (matplotlib for professional charts)
- ✅ Banking domain knowledge (understanding loan, transaction, and risk metrics)
- ✅ Software organization (modular scripts, clean file structure)
- ✅ Documentation (comprehensive README and inline comments)

## Future Enhancements

Potential extensions to build upon this foundation:
- Database integration (SQLite, PostgreSQL)
- Time-series analysis (trend forecasting)
- Advanced visualizations (dashboards with Plotly, Tableau)
- Predictive modeling (loan default prediction)
- API development (REST endpoints for metrics)
- Web dashboard (Flask, Django)

## License

This project is created for educational and portfolio purposes.

## Contact

For questions or feedback, contact the project maintainer.
