import pandas as pd
from pathlib import Path


# ============================================================
# SETTINGS
# ============================================================

DATA_DIR = Path(
    "data/simulated-data/data"
)

OUTPUT_DIR = Path(
    "data/processed"
)

OUTPUT_FILE = (
    OUTPUT_DIR /
    "transactions_20days.csv"
)


# ============================================================
# CREATE OUTPUT DIRECTORY
# ============================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# LOAD 20 DAYS
# ============================================================

files = sorted(
    DATA_DIR.glob("2018-04-*.pkl")
)[:20]


print("=" * 60)
print("AI FRAUD DETECTION")
print("DATA PREPARATION")
print("=" * 60)

print(
    f"\nFiles selected: {len(files)}"
)


frames = []

for file in files:

    print(
        f"Loading: {file.name}"
    )

    df = pd.read_pickle(file)

    frames.append(df)


# ============================================================
# COMBINE
# ============================================================

transactions = pd.concat(
    frames,
    ignore_index=True
)


# ============================================================
# BASIC CLEANING
# ============================================================

transactions = transactions.drop_duplicates()

transactions = transactions.sort_values(
    "TX_DATETIME"
).reset_index(drop=True)


# ============================================================
# SAVE
# ============================================================

transactions.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================
# SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("DATASET READY")
print("=" * 60)

print(
    f"\nTransactions: "
    f"{len(transactions):,}"
)

print(
    f"Columns: "
    f"{len(transactions.columns)}"
)

print(
    f"Fraud transactions: "
    f"{transactions['TX_FRAUD'].sum():,}"
)

print(
    f"Fraud percentage: "
    f"{transactions['TX_FRAUD'].mean() * 100:.2f}%"
)

print(
    f"\nSaved to:"
    f"\n{OUTPUT_FILE}"
)

print("\nColumns:")
print(
    transactions.columns.tolist()
)