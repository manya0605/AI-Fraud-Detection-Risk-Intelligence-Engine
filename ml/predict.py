import pandas as pd
import joblib

from features import create_features
from risk_engine import calculate_risk


# ============================================================
# SETTINGS
# ============================================================

DATA_PATH = "data/processed/transactions_20days.csv"
MODEL_PATH = "models/fraud_model.pkl"


# ============================================================
# LOAD MODEL
# ============================================================

print("=" * 60)
print("AI FRAUD DETECTION & RISK INTELLIGENCE")
print("=" * 60)

print("\nLoading trained model...")

saved_model = joblib.load(MODEL_PATH)

model = saved_model["model"]
feature_columns = saved_model["features"]


# ============================================================
# LOAD TRANSACTIONS
# ============================================================

df = pd.read_csv(DATA_PATH)

print(
    f"Loaded {len(df):,} transactions"
)


# ============================================================
# CREATE FEATURES
# ============================================================

df = create_features(df)


# ============================================================
# SELECT A SUSPICIOUS TRANSACTION
# ============================================================

# Use the actual fraud cases from the dataset for our
# first end-to-end demonstration.

fraud_transactions = df[
    df["TX_FRAUD"] == 1
]

if len(fraud_transactions) > 0:

    transaction = fraud_transactions.iloc[-1]

else:

    transaction = df.iloc[-1]


# ============================================================
# MODEL PREDICTION
# ============================================================

X = transaction[
    feature_columns
].to_frame().T

fraud_probability = model.predict_proba(
    X
)[0][1]

ml_prediction = int(
    fraud_probability >= 0.5
)


# ============================================================
# RISK ENGINE
# ============================================================

risk_result = calculate_risk(
    transaction,
    fraud_probability
)


# ============================================================
# DISPLAY RESULT
# ============================================================

print("\n" + "=" * 60)
print("TRANSACTION ANALYSIS")
print("=" * 60)

print(
    f"\nTransaction ID: "
    f"{transaction['TRANSACTION_ID']}"
)

print(
    f"Customer ID: "
    f"{transaction['CUSTOMER_ID']}"
)

print(
    f"Terminal ID: "
    f"{transaction['TERMINAL_ID']}"
)

print(
    f"Amount: "
    f"{transaction['TX_AMOUNT']:.2f}"
)

print(
    f"\nActual Fraud Label: "
    f"{int(transaction['TX_FRAUD'])}"
)

print(
    f"ML Fraud Probability: "
    f"{fraud_probability * 100:.2f}%"
)

print(
    f"ML Prediction: "
    f"{ml_prediction}"
)

print("\n" + "-" * 60)

print(
    f"RISK SCORE: "
    f"{risk_result['risk_score']}/100"
)

print(
    f"SEVERITY: "
    f"{risk_result['severity']}"
)

print(
    f"DECISION: "
    f"{risk_result['decision']}"
)

print("\nREASONS:")

for reason in risk_result["reasons"]:

    print(
        f"  • {reason}"
    )

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)