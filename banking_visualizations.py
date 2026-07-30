# Banking Analytics Project - Visualization Script
# This script creates matplotlib charts for key banking metrics and saves them to charts folder

# Import matplotlib for visualization and other libraries for data processing
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Initialize print statement to show script start
print("=" * 80)
print("BANKING ANALYTICS - VISUALIZATION SCRIPT")
print("=" * 80)
print()

# ============================================================================
# SECTION 1: LOAD DATA FROM CSV FILES
# ============================================================================

print("Loading data files for visualization...")

# Load customers data
customers_dict = {}  # Dictionary to store customer information
fhandle = open('files/customers.csv', 'r')
header = fhandle.readline()  # Skip header
for line in fhandle:
    line = line.rstrip()  # Remove whitespace
    parts = line.split(',')  # Split by comma
    customer_id = parts[0]  # Extract customer ID
    customers_dict[customer_id] = {
        'name': parts[1],
        'status': parts[5],
        'acquisition_channel': parts[6]
    }
fhandle.close()

# Load accounts data
accounts_dict = {}  # Dictionary to store account information
fhandle = open('files/accounts.csv', 'r')
header = fhandle.readline()  # Skip header
for line in fhandle:
    line = line.rstrip()  # Remove whitespace
    parts = line.split(',')  # Split by comma
    account_id = parts[0]  # Extract account ID
    accounts_dict[account_id] = {
        'customer_id': parts[1],
        'balance': float(parts[3]),
        'account_type': parts[2]
    }
fhandle.close()

# Load transactions data
transactions_list = []  # List to store all transactions
fhandle = open('files/transactions.csv', 'r')
header = fhandle.readline()  # Skip header
for line in fhandle:
    line = line.rstrip()  # Remove whitespace
    parts = line.split(',')  # Split by comma
    transaction = {
        'account_id': parts[1],
        'channel': parts[4],
        'amount': float(parts[3]),
        'processing_time': int(parts[6]),
        'error_status': parts[7]
    }
    transactions_list.append(transaction)  # Add to list
fhandle.close()

# Load loans data
loans_dict = {}  # Dictionary to store loan information
fhandle = open('files/loans.csv', 'r')
header = fhandle.readline()  # Skip header
for line in fhandle:
    line = line.rstrip()  # Remove whitespace
    parts = line.split(',')  # Split by comma
    loan_id = parts[0]  # Extract loan ID
    loans_dict[loan_id] = {
        'customer_id': parts[1],
        'loan_type': parts[2],
        'loan_amount': float(parts[3]),
        'interest_rate': float(parts[4]),
        'loan_status': parts[6],
        'approval_time': int(parts[7])
    }
fhandle.close()

# Load loan performance data
loan_performance_list = []  # List to store payment records
fhandle = open('files/loan_performance.csv', 'r')
header = fhandle.readline()  # Skip header
for line in fhandle:
    line = line.rstrip()  # Remove whitespace
    parts = line.split(',')  # Split by comma
    payment = {
        'payment_status': parts[4]
    }
    loan_performance_list.append(payment)  # Add to list
fhandle.close()

print("✓ Data files loaded successfully")
print()

# ============================================================================
# SECTION 2: PREPARE DATA FOR VISUALIZATIONS
# ============================================================================

print("Preparing data for chart generation...")

# Prepare transaction error rate by channel data
channel_errors = {}  # Dictionary to track errors by channel
channel_totals = {}  # Dictionary to track total transactions by channel
for transaction in transactions_list:
    channel = transaction['channel']  # Get channel name
    if channel not in channel_totals:  # Initialize if new channel
        channel_totals[channel] = 0
        channel_errors[channel] = 0
    channel_totals[channel] += 1  # Increment total count
    if transaction['error_status'] == 'Error':  # Check for error
        channel_errors[channel] += 1  # Increment error count

# Calculate error rates by channel
channel_error_rates = {}  # Dictionary to store error rate percentages
for channel in channel_totals:
    error_count = channel_errors[channel]  # Get error count
    total_count = channel_totals[channel]  # Get total count
    error_rate = (error_count / total_count) * 100  # Calculate percentage
    channel_error_rates[channel] = error_rate

# Prepare customer retention data
active_count = 0  # Counter for active customers
inactive_count = 0  # Counter for inactive customers
for customer_id in customers_dict:
    customer = customers_dict[customer_id]
    if customer['status'] == 'Active':  # Check if active
        active_count += 1
    else:  # Otherwise inactive
        inactive_count += 1

# Prepare loan approval status data
approved_count = 0  # Counter for approved loans
denied_count = 0  # Counter for denied loans
pending_count = 0  # Counter for pending loans
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    if loan['loan_status'] == 'Active':  # Active means approved
        approved_count += 1
    elif loan['loan_status'] == 'Denied':  # Denied status
        denied_count += 1
    elif loan['loan_status'] == 'Pending':  # Pending status
        pending_count += 1

# Prepare loan performance data (payment status breakdown)
paid_count = 0  # Counter for paid payments
late_count = 0  # Counter for late payments
defaulted_count = 0  # Counter for defaulted payments
for payment in loan_performance_list:
    status = payment['payment_status']  # Get payment status
    if status == 'Paid':  # Check if paid
        paid_count += 1
    elif status == 'Late':  # Check if late
        late_count += 1
    elif status == 'Defaulted':  # Check if defaulted
        defaulted_count += 1

# Prepare customer lifetime value by account type
clv_by_type = {}  # Dictionary to track CLV by account type
for account_id in accounts_dict:
    account = accounts_dict[account_id]
    account_type = account['account_type']  # Get account type
    balance = account['balance']  # Get balance
    if account_type not in clv_by_type:  # Initialize if new type
        clv_by_type[account_type] = 0
    clv_by_type[account_type] += balance  # Add to total

# Prepare loan distribution by type
loans_by_type = {}  # Dictionary to track loan counts by type
amounts_by_type = {}  # Dictionary to track total amounts by type
for loan_id in loans_dict:
    loan = loans_dict[loan_id]
    loan_type = loan['loan_type']  # Get loan type
    if loan_type not in loans_by_type:  # Initialize if new type
        loans_by_type[loan_type] = 0
        amounts_by_type[loan_type] = 0
    loans_by_type[loan_type] += 1  # Increment count
    amounts_by_type[loan_type] += loan['loan_amount']  # Add to total

print("✓ Data preparation complete")
print()

# ============================================================================
# SECTION 3: CREATE VISUALIZATIONS
# ============================================================================

print("Generating charts...")

# CHART 1: Transaction Error Rate by Channel
# Create figure with specific size for readability
fig1, ax1 = plt.subplots(figsize=(10, 6))

# Prepare data for bar chart
channels = list(channel_error_rates.keys())  # Get channel names
error_rates = list(channel_error_rates.values())  # Get error rate values

# Create bar chart with error rates
ax1.bar(channels, error_rates, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A'])
ax1.set_ylabel('Error Rate (%)', fontsize=12, fontweight='bold')  # Label y-axis
ax1.set_xlabel('Transaction Channel', fontsize=12, fontweight='bold')  # Label x-axis
ax1.set_title('Transaction Error Rate by Channel', fontsize=14, fontweight='bold')  # Add title
ax1.set_ylim(0, max(error_rates) + 5)  # Set y-axis limit with padding

# Add value labels on top of bars
for i, (channel, rate) in enumerate(zip(channels, error_rates)):
    ax1.text(i, rate + 0.5, f'{rate:.1f}%', ha='center', va='bottom', fontweight='bold')

# Add grid for easier reading
ax1.grid(axis='y', alpha=0.3, linestyle='--')

# Save figure to file
plt.tight_layout()  # Adjust spacing automatically
plt.savefig('charts/1_error_rate_by_channel.png', dpi=300, bbox_inches='tight')
print("✓ Chart 1: Transaction Error Rate by Channel saved")

# Close figure to free memory
plt.close(fig1)

# CHART 2: Customer Retention Status
# Create pie chart for customer status
fig2, ax2 = plt.subplots(figsize=(10, 6))

# Prepare data for pie chart
statuses = ['Active', 'Inactive']  # Status labels
counts = [active_count, inactive_count]  # Count values
colors = ['#2ECC71', '#E74C3C']  # Green for active, red for inactive

# Create pie chart
wedges, texts, autotexts = ax2.pie(counts, labels=statuses, autopct='%1.1f%%', 
                                     colors=colors, startangle=90, textprops={'fontsize': 12})

# Make percentage text bold
for autotext in autotexts:
    autotext.set_color('white')  # White text for visibility
    autotext.set_fontweight('bold')  # Bold for emphasis

# Add title
ax2.set_title('Customer Retention Status', fontsize=14, fontweight='bold')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/2_customer_retention.png', dpi=300, bbox_inches='tight')
print("✓ Chart 2: Customer Retention Status saved")

plt.close(fig2)

# CHART 3: Loan Application Status
# Create pie chart for loan status breakdown
fig3, ax3 = plt.subplots(figsize=(10, 6))

# Prepare data for pie chart
loan_statuses = ['Approved', 'Denied', 'Pending']  # Status labels
loan_counts = [approved_count, denied_count, pending_count]  # Count values
loan_colors = ['#27AE60', '#E74C3C', '#F39C12']  # Green, red, orange

# Create pie chart
wedges, texts, autotexts = ax3.pie(loan_counts, labels=loan_statuses, autopct='%1.1f%%',
                                     colors=loan_colors, startangle=90, textprops={'fontsize': 12})

# Make percentage text bold and white
for autotext in autotexts:
    autotext.set_color('white')  # White text
    autotext.set_fontweight('bold')  # Bold text

# Add title
ax3.set_title('Loan Application Status Distribution', fontsize=14, fontweight='bold')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/3_loan_status_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Chart 3: Loan Application Status saved")

plt.close(fig3)

# CHART 4: Loan Payment Performance
# Create bar chart for payment status breakdown
fig4, ax4 = plt.subplots(figsize=(10, 6))

# Prepare data for bar chart
payment_statuses = ['Paid On-Time', 'Late Payment', 'Defaulted']  # Status labels
payment_counts = [paid_count, late_count, defaulted_count]  # Count values
payment_colors = ['#27AE60', '#F39C12', '#E74C3C']  # Green, orange, red

# Create bar chart
bars = ax4.bar(payment_statuses, payment_counts, color=payment_colors, edgecolor='black', linewidth=1.5)

# Label y-axis and x-axis
ax4.set_ylabel('Number of Payments', fontsize=12, fontweight='bold')
ax4.set_xlabel('Payment Status', fontsize=12, fontweight='bold')
ax4.set_title('Loan Payment Performance', fontsize=14, fontweight='bold')

# Add value labels on top of bars
for bar, count in zip(bars, payment_counts):
    height = bar.get_height()  # Get bar height
    ax4.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(count)}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Add grid for readability
ax4.grid(axis='y', alpha=0.3, linestyle='--')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/4_loan_payment_performance.png', dpi=300, bbox_inches='tight')
print("✓ Chart 4: Loan Payment Performance saved")

plt.close(fig4)

# CHART 5: Customer Lifetime Value by Account Type
# Create bar chart for CLV by account type
fig5, ax5 = plt.subplots(figsize=(10, 6))

# Prepare data for bar chart
account_types = list(clv_by_type.keys())  # Get account type names
clv_values = list(clv_by_type.values())  # Get CLV values

# Create bar chart
bars = ax5.bar(account_types, clv_values, color=['#3498DB', '#2ECC71', '#9B59B6'], 
               edgecolor='black', linewidth=1.5)

# Label y-axis and x-axis
ax5.set_ylabel('Total Customer Assets ($)', fontsize=12, fontweight='bold')
ax5.set_xlabel('Account Type', fontsize=12, fontweight='bold')
ax5.set_title('Customer Lifetime Value by Account Type', fontsize=14, fontweight='bold')

# Format y-axis as currency
ax5.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Add value labels on top of bars
for bar, value in zip(bars, clv_values):
    height = bar.get_height()  # Get bar height
    ax5.text(bar.get_x() + bar.get_width()/2., height,
            f'${value/1000:.1f}K', ha='center', va='bottom', fontweight='bold')

# Add grid for readability
ax5.grid(axis='y', alpha=0.3, linestyle='--')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/5_clv_by_account_type.png', dpi=300, bbox_inches='tight')
print("✓ Chart 5: Customer Lifetime Value by Account Type saved")

plt.close(fig5)

# CHART 6: Loan Distribution by Type
# Create bar chart for loan counts by type
fig6, ax6 = plt.subplots(figsize=(10, 6))

# Prepare data for bar chart
loan_types = list(loans_by_type.keys())  # Get loan type names
loan_type_counts = list(loans_by_type.values())  # Get loan counts

# Create bar chart
bars = ax6.bar(loan_types, loan_type_counts, color=['#E74C3C', '#3498DB', '#F39C12'],
               edgecolor='black', linewidth=1.5)

# Label y-axis and x-axis
ax6.set_ylabel('Number of Loans', fontsize=12, fontweight='bold')
ax6.set_xlabel('Loan Type', fontsize=12, fontweight='bold')
ax6.set_title('Loan Distribution by Type', fontsize=14, fontweight='bold')

# Add value labels on top of bars
for bar, count in zip(bars, loan_type_counts):
    height = bar.get_height()  # Get bar height
    ax6.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(count)}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Add grid for readability
ax6.grid(axis='y', alpha=0.3, linestyle='--')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/6_loan_distribution_by_type.png', dpi=300, bbox_inches='tight')
print("✓ Chart 6: Loan Distribution by Type saved")

plt.close(fig6)

# CHART 7: Transaction Volume by Channel
# Create bar chart for transaction volume
fig7, ax7 = plt.subplots(figsize=(10, 6))

# Prepare data for bar chart
channels_list = list(channel_totals.keys())  # Get channel names
transaction_counts = list(channel_totals.values())  # Get transaction counts

# Create bar chart
bars = ax7.bar(channels_list, transaction_counts, color=['#16A085', '#8E44AD', '#E67E22', '#C0392B'],
               edgecolor='black', linewidth=1.5)

# Label y-axis and x-axis
ax7.set_ylabel('Number of Transactions', fontsize=12, fontweight='bold')
ax7.set_xlabel('Channel', fontsize=12, fontweight='bold')
ax7.set_title('Transaction Volume by Channel', fontsize=14, fontweight='bold')

# Add value labels on top of bars
for bar, count in zip(bars, transaction_counts):
    height = bar.get_height()  # Get bar height
    ax7.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(count)}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Add grid for readability
ax7.grid(axis='y', alpha=0.3, linestyle='--')

# Save figure to file
plt.tight_layout()
plt.savefig('charts/7_transaction_volume_by_channel.png', dpi=300, bbox_inches='tight')
print("✓ Chart 7: Transaction Volume by Channel saved")

plt.close(fig7)

# Print completion message
print()
print("=" * 80)
print("✓ All visualizations generated successfully!")
print("✓ Charts saved to: charts/")
print("=" * 80)
print()
print("Chart Summary:")
print("  1. Transaction Error Rate by Channel")
print("  2. Customer Retention Status")
print("  3. Loan Application Status Distribution")
print("  4. Loan Payment Performance")
print("  5. Customer Lifetime Value by Account Type")
print("  6. Loan Distribution by Type")
print("  7. Transaction Volume by Channel")
print()
