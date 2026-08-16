import pandas as pd

from sequence_analyzer import analyze_transaction_sequence


DATA_PATH = (
    "data/processed/transactions_20days.csv"
)


df = pd.read_csv(
    DATA_PATH
)

df["TX_DATETIME"] = pd.to_datetime(
    df["TX_DATETIME"]
)


# Pick a customer with transaction history
customer_id = df[
    "CUSTOMER_ID"
].iloc[0]


customer_transactions = df[
    df["CUSTOMER_ID"] == customer_id
].sort_values(
    "TX_DATETIME"
)


current_amount = 50000


result = analyze_transaction_sequence(
    customer_transactions,
    current_amount
)


print("\n===================================")
print(" TRANSACTION SEQUENCE ANALYSIS")
print("===================================\n")

print(
    f"Customer ID: {customer_id}"
)

print(
    f"Current Amount: ₹{current_amount:,.2f}"
)

print(
    f"\nSequence Risk Score: "
    f"{result['sequence_risk_score']}/100"
)

print(
    f"Pattern: "
    f"{result['pattern']}"
)

print(
    f"Alert: "
    f"{result['alert']}"
)

print(
    f"Recent Average Amount: "
    f"₹{result['recent_average_amount']:,.2f}"
)

print(
    f"Current Amount Ratio: "
    f"{result['current_amount_ratio']}x"
)

print("\nReasons:")

for reason in result["reasons"]:

    print(
        f"  • {reason}"
    )

print(
    "\n==================================="
)