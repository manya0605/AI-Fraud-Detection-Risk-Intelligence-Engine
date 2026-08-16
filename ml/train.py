import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score
)

from features import create_features


# ============================================================
# SETTINGS
# ============================================================

DATA_PATH = "data/processed/transactions_20days.csv"
MODEL_PATH = "models/fraud_model.pkl"


# ============================================================
# LOAD DATA
# ============================================================

print("=" * 60)
print("AI FRAUD DETECTION")
print("MODEL TRAINING")
print("=" * 60)

print("\nLoading dataset...")

df = pd.read_csv(DATA_PATH)

print(
    f"Loaded {len(df):,} transactions"
)


# ============================================================
# FEATURE ENGINEERING
# ============================================================

print("\nCreating features...")

df = create_features(df)


# ============================================================
# SELECT FEATURES
# ============================================================

FEATURE_COLUMNS = [
    "TX_AMOUNT",

    "TX_TIME_SECONDS",
    "TX_TIME_DAYS",

    "TX_DURING_WEEKEND",
    "TX_DURING_NIGHT",

    "CUSTOMER_ID_NB_TX_1DAY_WINDOW",
    "CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW",

    "CUSTOMER_ID_NB_TX_7DAY_WINDOW",
    "CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW",

    "CUSTOMER_ID_NB_TX_30DAY_WINDOW",
    "CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW",

    "TERMINAL_ID_NB_TX_1DAY_WINDOW",
    "TERMINAL_ID_RISK_1DAY_WINDOW",

    "TERMINAL_ID_NB_TX_7DAY_WINDOW",
    "TERMINAL_ID_RISK_7DAY_WINDOW",

    "TERMINAL_ID_NB_TX_30DAY_WINDOW",
    "TERMINAL_ID_RISK_30DAY_WINDOW",

    "amount_log",

    "customer_amount_deviation_1d",
    "customer_amount_deviation_7d",
    "customer_amount_deviation_30d",

    "customer_velocity_1d",
    "customer_velocity_7d",
    "customer_velocity_30d",

    "terminal_velocity_1d",
    "terminal_velocity_7d",
    "terminal_velocity_30d",

    "terminal_risk_1d",
    "terminal_risk_7d",
    "terminal_risk_30d",

    "hour",
    "day_of_week",

    "hour_sin",
    "hour_cos",
    "day_sin",
    "day_cos",

    "customer_activity_score",
    "terminal_risk_score",

    "high_value_transaction"
]


X = df[FEATURE_COLUMNS]

y = df["TX_FRAUD"]


# ============================================================
# TRAIN / TEST SPLIT
# ============================================================

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print(
    f"Training transactions: {len(X_train):,}"
)

print(
    f"Testing transactions: {len(X_test):,}"
)

print(
    f"Training fraud cases: {y_train.sum():,}"
)

print(
    f"Testing fraud cases: {y_test.sum():,}"
)


# ============================================================
# TRAIN RANDOM FOREST
# ============================================================

print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=150,
    max_depth=12,
    min_samples_leaf=3,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)


print("Training completed.")


# ============================================================
# PREDICTION
# ============================================================

print("\nEvaluating model...")

predictions = model.predict(
    X_test
)

probabilities = model.predict_proba(
    X_test
)[:, 1]


# ============================================================
# EVALUATION
# ============================================================

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(
    "\nClassification Report:\n"
)

print(
    classification_report(
        y_test,
        predictions,
        digits=4
    )
)

print(
    "\nConfusion Matrix:\n"
)

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

auc = roc_auc_score(
    y_test,
    probabilities
)

print(
    f"\nROC-AUC Score: {auc:.4f}"
)


# ============================================================
# FEATURE IMPORTANCE
# ============================================================

importance = pd.DataFrame({
    "feature": FEATURE_COLUMNS,
    "importance": model.feature_importances_
})

importance = importance.sort_values(
    "importance",
    ascending=False
)


print(
    "\nTop 15 Important Features:\n"
)

print(
    importance.head(15).to_string(
        index=False
    )
)


# ============================================================
# SAVE MODEL
# ============================================================

joblib.dump(
    {
        "model": model,
        "features": FEATURE_COLUMNS
    },
    MODEL_PATH
)

print(
    f"\nModel saved to:\n{MODEL_PATH}"
)

print("\n" + "=" * 60)
print("TRAINING COMPLETE")
print("=" * 60)