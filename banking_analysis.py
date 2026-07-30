# Banking Analytics Project - Main Analysis Script
# This script calculates key banking metrics across transactions, customers, loans, and risk/compliance

# Import standard library modules for calculations and date handling
from datetime import datetime, timedelta

# Initialize print statement to show script start
print("=" * 80)
print("BANKING ANALYTICS - COMPREHENSIVE ANALYSIS SCRIPT")
print("=" * 80)
print()

# ============================================================================
# SECTION 1: LOAD AND PARSE ALL CSV FILES
# ============================================================================

print("Loading data files...")

# Load customers data from CSV file
customers_dict = {}  # Dictionary to store customer information
fhandle = open('files/customers.csv', 'r')
header = fhandle.readline()  # Skip header line
for line in fhandle:
    line = line.rstrip()  # Remove trailing whitespace
    parts = line.split(',')  # Split by comma delimiter
    customer_id = parts[0]  # Extract customer ID
    # Store customer data in dictionary with customer_id as key
    customers_dict[customer_id] = {
        'name': parts[1],
        'email': parts[2],
        'account_open_date': parts[3],
        'account_type': parts[4],
        'status': parts[5],
        'acquisition_channel': parts[6]
    }
fhandle.close()  # Close file after reading

# Load accounts data from CSV file
accounts_dict = {}  # Dictionary to store account information
fhandle = open('files/accounts.csv', 'r')
header = fhandle.readline()  # Skip header line
for line in fhandle:
    line = line.rstrip()  # Remove trailing whitespace
    parts = line.split(',')  # Split by comma delimiter
    account_id = parts[0]  # Extract account ID
    customer_id = parts[1]  # Extract customer ID for linking
    # Store account data indexed by account_id
    accounts_dict[account_id] = {
        'customer_id': customer_id,
        'account_type': parts[2],
        'balance': float(parts[3]),
        'monthly_fee': float(parts[4]),
        'opened_date': parts[5],
        'status': parts[6]
    }
fhandle.close()  # Close file after reading

# Load transactions data from CSV file
transactions_list = []  # List to store all transactions
fhandle = open('files/transactions.csv', 'r')
header = fhandle.readline()  # Skip header line
for line in fhandle:
    line = line.rstrip()  # Remove trailing whitespace
    parts = line.split(',')  # Split by comma delimiter
    # Create transaction record with all relevant fields
    transaction = {
        'transaction_id': parts[0],
        'account_id': parts[1],
        'transaction_type': parts[2],
        'amount': float(parts[3]),
        'channel': parts[4],
        'date': parts[5],
        'processing_time': int(parts[6]),
        'error_status': parts[7],
        'fraud_flag': parts[8]
    }
    transactions_list.append(transaction)  # Add transaction to list
fhandle.close()  # Close file after reading

# Load loans data from CSV file
loans_dict = {}  # Dictionary to store loan information
fhandle = open('files/loans.csv', 'r')
header = fhandle.readline()  # Skip header line
for line in fhandle:
    line = line.rstrip()  # Remove trailing whitespace
    parts = line.split(',')  # Split by comma delimiter
    loan_id = parts[0]  # Extract loan ID
    # Store loan data indexed by loan_id
    loans_dict[loan_id] = {
        'customer_id': parts[1],
        'loan_type': parts[2],
        'loan_amount': float(parts[3]),
        'interest_rate': float(parts[4]),
        'approval_date': parts[5],
        'loan_status': parts[6],
        'months_to_approval': int(parts[7])
    }
fhandle.close()  # Close file after reading

# Load loan performance data from CSV file
loan_performance_list = []  # List to store all loan payment records
fhandle = open('files/loan_performance.csv', 'r')
header = fhandle.readline()  # Skip header line
for line in fhandle:
    line = line.rstrip()  # Remove trailing whitespace
    parts = line.split(',')  # Split by comma delimiter
    # Create loan payment record
    payment = {
        'loan_id': parts[0],
        'payment_date': parts[1],
        'expected_payment': float(parts[2]),
        'actual_payment': float(parts[3]),
        'payment_status': parts[4],
        'days_late': int(parts[5])
    }
    loan_performance_list.append(payment)  # Add payment record to list
fhandle.close()  # Close file after reading

print("✓ All data files loaded successfully")
print()

# ============================================================================
# SECTION 2: TRANSACTION & PROCESSING ANALYTICS
# ============================================================================

print("Calculating Transaction & Processing Metrics...")
print()

# Calculate total transaction count for baseline
total_transactions = len(transactions_list)

# Calculate error rate - percentage of transactions with errors
error_count = 0
for transaction in transactions_list:
    if transaction['error_status'] == 'Error':  # Count transactions marked as Error
        error_count += 1
error_rate = (error_count / total_transactions) * 100  # Convert to percentage

# Calculate average processing time in minutes
total_processing_time = 0
for transaction in transactions_list:
    total_processing_time += transaction['processing_time']  # Sum all processing times
avg_processing_time = total_processing_time / total_transactions  # Divide by count

# Calculate transaction volume by channel
channel_breakdown = {}  # Dictionary to track transactions by channel
for transaction in transactions_list:
    channel = transaction['channel']  # Extract channel name
    if channel not in channel_breakdown:  # Check if channel already tracked
        channel_breakdown[channel] = 0
    channel_breakdown[channel] += 1  # Increment count for channel

# Calculate fraud flag count for fraud detection metric
fraud_count = 0
for transaction in transactions_list:
    if transaction['fraud_flag'] == 'Yes':  # Count transactions flagged as fraud
        fraud_count += 1
fraud_detection_rate = (fraud_count / total_transactions) * 100  # Convert to percentage

# Calculate average processing time by channel
channel_processing = {}  # Dictionary to track processing time by channel
channel_counts = {}  # Dictionary to track transaction count by channel
for transaction in transactions_list:
    channel = transaction['channel']  # Extract channel name
    if channel not in channel_processing:  # Initialize if new channel
        channel_processing[channel] = 0
        channel_counts[channel] = 0
    channel_processing[channel] += transaction['processing_time']  # Add to total time
    channel_counts[channel] += 1  # Increment transaction count

# Calculate average processing time per channel
channel_avg_processing = {}
for channel in channel_processing:
    channel_avg_processing[channel] = channel_processing[channel] / channel_counts[channel]

# Print transaction metrics to console
print("TRANSACTION & PROCESSING ANALYTICS")
print("-" * 50)
print(f"Total Transactions Processed: {total_transactions}")
print(f"Transaction Error Rate: {error_rate:.2f}%")
print(f"Average Processing Time: {avg_processing_time:.2f} minutes")
print(f"Fraud Detection Rate: {fraud_detection_rate:.2f}%")
print()
print("Transaction Volume by Channel:")
for channel in sorted(channel_breakdown.keys()):
    count = channel_breakdown[channel]  # Get transaction count for channel
    percentage = (count / total_transactions) * 100  # Calculate percentage
    avg_time = channel_avg_processing[channel]  # Get average time for channel
    print(f"  {channel}: {count} transactions ({percentage:.1f}%), Avg Time: {avg_time:.1f} min")
print()

# ============================================================================
# SECTION 3: CUSTOMER & ACCOUNT ANALYTICS
# ============================================================================

print("Calculating Customer & Account Metrics...")
print()

# Calculate customer retention rate - percentage of customers still active
active_customer_count = 0
inactive_customer_count = 0
for customer_id in customers_dict:
    customer = customers_dict[customer_id]
    if customer['status'] == 'Active':  # Count active customers
        active_customer_count += 1
    else:  # Count inactive customers
        inactive_customer_count += 1
total_customers = active_customer_count + inactive_customer_count
retention_rate = (active_customer_count / total_customers) * 100  # Convert to percentage

# Calculate average account balance across all accounts
total_balance = 0
for account_id in accounts_dict:
    account = accounts_dict[account_id]
    total_balance += account['balance']  # Sum all account balances
avg_account_balance = total_balance / len(accounts_dict)  # Divide by account count

# Calculate customer lifetime value (CLV) - sum of account balances by customer
customer_clv = {}  # Dictionary to store CLV by customer
for account_id in accounts_dict:
    account = accounts_dict[account_id]
    customer_id = account['customer_id']  # Get customer ID from account
    balance = account['balance']  # Get account balance
    if customer_id not in customer_clv:  # Initialize if new customer
        customer_clv[customer_id] = 0
    customer_clv[customer_id] += balance  # Add balance to customer total

# Calculate acquisition cost estimate (cost per channel)
acquisition_cost = {}  # Dictionary to track acquisition cost by channel
channel_customer_count = {}  # Dictionary to track customer count by channel
for customer_id in customers_dict:
    customer = customers_dict[customer_id]
    channel = customer['acquisition_channel']  # Get acquisition channel
    if channel not in channel_customer_count:  # Initialize if new channel
        channel_customer_count[channel] = 0
    channel_customer_count[channel] += 1  # Increment customer count for channel

# Estimate acquisition cost as 500 per customer per channel (simplified model)
for channel in channel_customer_count:
    count = channel_customer_count[channel]
    acquisition_cost[channel] = 500 * count  # Simple cost model

# Calculate total monthly fee revenue
total_monthly_fees = 0
for account_id in accounts_dict:
    account = accounts_dict[account_id]
    total_monthly_fees += account['monthly_fee']  # Sum all monthly fees

# Print customer metrics to console
print("CUSTOMER & ACCOUNT ANALYTICS")
print("-" * 50)
print(f"Total Customers: {total_customers}")
print(f"Active Customers: {active_customer_count}")
print(f"Inactive Customers: {inactive_customer_count}")
print(f"Customer Retention Rate: {retention_rate:.2f}%")
print()
print(f"Average Account Balance: ${avg_account_balance:,.2f}")
print(f"Total Customer Assets: ${total_balance:,.2f}")
print(f"Average Monthly Fee Revenue: ${total_monthly_fees:,.2f}")
print()
print("Average Customer Lifetime Value by Account Type:")
for account_type in set(acc['account_type'] for acc in accounts_dict.values()):
    type_clv_list = []
    for account_id in accounts_dict:
        if accounts_dict[account_id]['account_type'] == account_type:
            customer_id = accounts_dict[account_id]['customer_id']
            if customer_id in customer_clv:
                type_clv_list.append(customer_clv[customer_id])
    if len(type_clv_list) > 0:
        avg_type_clv = sum(type_clv_list) / len(type_clv_list)  # Calculate average
        print(f"  {account_type}: ${avg_type_clv:,.2f}")
print()

# ============================================================================
# SECTION 4: LOAN PORTFOLIO ANALYTICS
# ============================================================================

print("Calculating Loan Portfolio Metrics...")
print()

# Calculate loan approval rate - percentage of loans approved
approved_loans = 0
denied_loans = 0
pending_loans = 0
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    if loan['loan_status'] == 'Active':  # Count approved loans
        approved_loans += 1
    elif loan['loan_status'] == 'Denied':  # Count denied loans
        denied_loans += 1
    elif loan['loan_status'] == 'Pending':  # Count pending loans
        pending_loans += 1
total_loans = approved_loans + denied_loans + pending_loans
approval_rate = (approved_loans / (approved_loans + denied_loans)) * 100  # Percentage of approved vs approved+denied

# Calculate loan default rate from performance data
defaulted_loans = 0
late_payment_loans = 0
on_time_payment_loans = 0
unique_loans_in_performance = set()  # Track unique loans
for payment in loan_performance_list:
    loan_id = payment['loan_id']
    unique_loans_in_performance.add(loan_id)  # Add to unique set
    if payment['payment_status'] == 'Defaulted':  # Count defaulted payments
        defaulted_loans += 1
    elif payment['payment_status'] == 'Late':  # Count late payments
        late_payment_loans += 1
    elif payment['payment_status'] == 'Paid':  # Count on-time payments
        on_time_payment_loans += 1

# Calculate default rate as percentage
total_payments = len(loan_performance_list)
if total_payments > 0:
    default_rate = (defaulted_loans / total_payments) * 100  # Convert to percentage
    late_rate = (late_payment_loans / total_payments) * 100  # Convert to percentage
else:
    default_rate = 0
    late_rate = 0

# Calculate average approval time in months
total_approval_time = 0
approved_loan_count = 0
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    if loan['loan_status'] == 'Active' or loan['loan_status'] == 'Denied':  # Only count completed applications
        total_approval_time += loan['months_to_approval']  # Add approval time
        approved_loan_count += 1
if approved_loan_count > 0:
    avg_approval_time = total_approval_time / approved_loan_count  # Calculate average
else:
    avg_approval_time = 0

# Calculate total interest income (simplified as annual calculation)
total_interest_income = 0
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    if loan['loan_status'] == 'Active':  # Only calculate for active loans
        annual_interest = loan['loan_amount'] * (loan['interest_rate'] / 100)  # Calculate annual interest
        total_interest_income += annual_interest  # Add to total

# Calculate loan distribution by type
loan_by_type = {}  # Dictionary to track loans by type
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    loan_type = loan['loan_type']  # Get loan type
    if loan_type not in loan_by_type:  # Initialize if new type
        loan_by_type[loan_type] = {'count': 0, 'total_amount': 0}
    loan_by_type[loan_type]['count'] += 1  # Increment loan count
    loan_by_type[loan_type]['total_amount'] += loan['loan_amount']  # Add to total amount

# Print loan metrics to console
print("LOAN PORTFOLIO ANALYTICS")
print("-" * 50)
print(f"Total Loans: {total_loans}")
print(f"Active Loans: {approved_loans}")
print(f"Denied Loans: {denied_loans}")
print(f"Pending Loans: {pending_loans}")
print(f"Loan Approval Rate: {approval_rate:.2f}%")
print()
print(f"Average Approval Time: {avg_approval_time:.1f} months")
print(f"Estimated Annual Interest Income: ${total_interest_income:,.2f}")
print()
print("Loan Performance Metrics:")
print(f"  On-Time Payments: {on_time_payment_loans} ({(on_time_payment_loans/total_payments)*100:.1f}%)")
print(f"  Late Payments: {late_payment_loans} ({late_rate:.1f}%)")
print(f"  Defaulted Payments: {defaulted_loans} ({default_rate:.1f}%)")
print()
print("Loan Distribution by Type:")
for loan_type in sorted(loan_by_type.keys()):
    type_data = loan_by_type[loan_type]
    count = type_data['count']  # Get loan count
    total_amount = type_data['total_amount']  # Get total amount
    avg_amount = total_amount / count  # Calculate average
    print(f"  {loan_type}: {count} loans, Total: ${total_amount:,.2f}, Avg: ${avg_amount:,.2f}")
print()

# ============================================================================
# SECTION 5: RISK & COMPLIANCE ANALYTICS
# ============================================================================

print("Calculating Risk & Compliance Metrics...")
print()

# Fraud detection rate already calculated above
# Calculate chargeback estimate (simplified as percentage of defaulted loans)
chargeback_count = defaulted_loans  # Estimate chargebacks from defaulted loans
chargeback_rate = (chargeback_count / total_loans) * 100 if total_loans > 0 else 0

# Calculate compliance violations (estimated from error transactions)
compliance_violations = error_count  # Use error count as proxy for compliance issues
compliance_violation_rate = (compliance_violations / total_transactions) * 100

# Calculate transaction error breakdown
error_by_channel = {}  # Dictionary to track errors by channel
for transaction in transactions_list:
    if transaction['error_status'] == 'Error':  # Only process error transactions
        channel = transaction['channel']  # Get channel
        if channel not in error_by_channel:  # Initialize if new channel
            error_by_channel[channel] = 0
        error_by_channel[channel] += 1  # Increment error count for channel

# Calculate risk score (simplified metric based on multiple factors)
risk_factors = [
    ('Fraud Detection Rate', fraud_detection_rate, 5),  # Weight: 5
    ('Default Rate', default_rate, 4),  # Weight: 4
    ('Late Payment Rate', late_rate, 3),  # Weight: 3
    ('Error Rate', error_rate, 2)  # Weight: 2
]

# Calculate weighted risk score (0-100 scale where higher = riskier)
total_weight = sum(weight for _, _, weight in risk_factors)
weighted_risk_score = sum((rate / 100) * weight for _, rate, weight in risk_factors) / total_weight * 100

# Print risk and compliance metrics to console
print("RISK & COMPLIANCE ANALYTICS")
print("-" * 50)
print(f"Fraud Detection Rate: {fraud_detection_rate:.2f}%")
print(f"Estimated Chargeback Rate: {chargeback_rate:.2f}%")
print(f"Compliance Violation Rate (via errors): {compliance_violation_rate:.2f}%")
print()
print("Error Distribution by Channel:")
for channel in sorted(error_by_channel.keys()):
    errors = error_by_channel[channel]  # Get error count for channel
    channel_total = channel_breakdown[channel]  # Get total transactions for channel
    error_pct = (errors / channel_total) * 100  # Calculate error percentage
    print(f"  {channel}: {errors} errors ({error_pct:.1f}%)")
print()
print(f"Overall Risk Score (0-100, higher = more risk): {weighted_risk_score:.2f}")
print()

# ============================================================================
# SECTION 6: WRITE ALL RESULTS TO OUTPUT FILE
# ============================================================================

print("Writing results to analysis_output.txt...")

# Open output file for writing
fhandle = open('analysis_output.txt', 'w')

# Write header information
fhandle.write("=" * 80 + "\n")
fhandle.write("BANKING ANALYTICS - COMPREHENSIVE ANALYSIS REPORT\n")
fhandle.write("=" * 80 + "\n")
fhandle.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
fhandle.write("\n")

# Write Transaction & Processing Metrics section
fhandle.write("SECTION 1: TRANSACTION & PROCESSING ANALYTICS\n")
fhandle.write("-" * 80 + "\n")
fhandle.write(f"Total Transactions Processed: {total_transactions}\n")
fhandle.write(f"Transaction Error Rate: {error_rate:.2f}%\n")
fhandle.write(f"Average Processing Time: {avg_processing_time:.2f} minutes\n")
fhandle.write(f"Fraud Detection Rate: {fraud_detection_rate:.2f}%\n")
fhandle.write("\nTransaction Volume by Channel:\n")
for channel in sorted(channel_breakdown.keys()):
    count = channel_breakdown[channel]
    percentage = (count / total_transactions) * 100
    avg_time = channel_avg_processing[channel]
    fhandle.write(f"  {channel}: {count} ({percentage:.1f}%), Avg Time: {avg_time:.1f} min\n")
fhandle.write("\n")

# Write Customer & Account Metrics section
fhandle.write("SECTION 2: CUSTOMER & ACCOUNT ANALYTICS\n")
fhandle.write("-" * 80 + "\n")
fhandle.write(f"Total Customers: {total_customers}\n")
fhandle.write(f"Active Customers: {active_customer_count}\n")
fhandle.write(f"Retention Rate: {retention_rate:.2f}%\n")
fhandle.write(f"Average Account Balance: ${avg_account_balance:,.2f}\n")
fhandle.write(f"Total Customer Assets: ${total_balance:,.2f}\n")
fhandle.write(f"Average Monthly Fee Revenue: ${total_monthly_fees:,.2f}\n")
fhandle.write("\nAverage Customer Lifetime Value by Account Type:\n")
for account_type in set(acc['account_type'] for acc in accounts_dict.values()):
    type_clv_list = []
    for account_id in accounts_dict:
        if accounts_dict[account_id]['account_type'] == account_type:
            customer_id = accounts_dict[account_id]['customer_id']
            if customer_id in customer_clv:
                type_clv_list.append(customer_clv[customer_id])
    if len(type_clv_list) > 0:
        avg_type_clv = sum(type_clv_list) / len(type_clv_list)
        fhandle.write(f"  {account_type}: ${avg_type_clv:,.2f}\n")
fhandle.write("\n")

# Write Loan Portfolio Metrics section
fhandle.write("SECTION 3: LOAN PORTFOLIO ANALYTICS\n")
fhandle.write("-" * 80 + "\n")
fhandle.write(f"Total Loans: {total_loans}\n")
fhandle.write(f"Active Loans: {approved_loans}\n")
fhandle.write(f"Loan Approval Rate: {approval_rate:.2f}%\n")
fhandle.write(f"Average Approval Time: {avg_approval_time:.1f} months\n")
fhandle.write(f"Estimated Annual Interest Income: ${total_interest_income:,.2f}\n")
fhandle.write("\nLoan Performance:\n")
fhandle.write(f"  On-Time Payments: {on_time_payment_loans}\n")
fhandle.write(f"  Late Payments: {late_payment_loans} ({late_rate:.1f}%)\n")
fhandle.write(f"  Defaulted Payments: {defaulted_loans} ({default_rate:.1f}%)\n")
fhandle.write("\nLoan Distribution by Type:\n")
for loan_type in sorted(loan_by_type.keys()):
    type_data = loan_by_type[loan_type]
    count = type_data['count']
    total_amount = type_data['total_amount']
    avg_amount = total_amount / count
    fhandle.write(f"  {loan_type}: {count} loans, Total: ${total_amount:,.2f}\n")
fhandle.write("\n")

# Write Risk & Compliance Metrics section
fhandle.write("SECTION 4: RISK & COMPLIANCE ANALYTICS\n")
fhandle.write("-" * 80 + "\n")
fhandle.write(f"Fraud Detection Rate: {fraud_detection_rate:.2f}%\n")
fhandle.write(f"Estimated Chargeback Rate: {chargeback_rate:.2f}%\n")
fhandle.write(f"Compliance Violation Rate: {compliance_violation_rate:.2f}%\n")
fhandle.write(f"Overall Risk Score (0-100): {weighted_risk_score:.2f}\n")
fhandle.write("\nError Distribution by Channel:\n")
for channel in sorted(error_by_channel.keys()):
    errors = error_by_channel[channel]
    channel_total = channel_breakdown[channel]
    error_pct = (errors / channel_total) * 100
    fhandle.write(f"  {channel}: {errors} errors ({error_pct:.1f}%)\n")
fhandle.write("\n")

# Write summary footer
fhandle.write("=" * 80 + "\n")
fhandle.write("END OF REPORT\n")
fhandle.write("=" * 80 + "\n")

# Close the output file
fhandle.close()

# Print completion message
print("✓ Results written to analysis_output.txt")
print()
print("Banking analytics analysis complete!")
