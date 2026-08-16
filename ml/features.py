import pandas as pd
import numpy as np


def create_features(df: pd.DataFrame) -> pd.DataFrame:

    data = df.copy()

    # ---------------------------------------------------------
    # Convert timestamp
    # ---------------------------------------------------------

    data["TX_DATETIME"] = pd.to_datetime(
        data["TX_DATETIME"]
    )

    # ---------------------------------------------------------
    # Amount-based features
    # ---------------------------------------------------------

    data["amount_log"] = np.log1p(
        data["TX_AMOUNT"]
    )

    # Customer spending deviation
    data["customer_amount_deviation_1d"] = (
        data["TX_AMOUNT"]
        / (data["CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW"] + 1e-6)
    )

    data["customer_amount_deviation_7d"] = (
        data["TX_AMOUNT"]
        / (data["CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW"] + 1e-6)
    )

    data["customer_amount_deviation_30d"] = (
        data["TX_AMOUNT"]
        / (data["CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW"] + 1e-6)
    )

    # ---------------------------------------------------------
    # Transaction velocity
    # ---------------------------------------------------------

    data["customer_velocity_1d"] = (
        data["CUSTOMER_ID_NB_TX_1DAY_WINDOW"]
    )

    data["customer_velocity_7d"] = (
        data["CUSTOMER_ID_NB_TX_7DAY_WINDOW"]
    )

    data["customer_velocity_30d"] = (
        data["CUSTOMER_ID_NB_TX_30DAY_WINDOW"]
    )

    # ---------------------------------------------------------
    # Terminal behavior
    # ---------------------------------------------------------

    data["terminal_velocity_1d"] = (
        data["TERMINAL_ID_NB_TX_1DAY_WINDOW"]
    )

    data["terminal_velocity_7d"] = (
        data["TERMINAL_ID_NB_TX_7DAY_WINDOW"]
    )

    data["terminal_velocity_30d"] = (
        data["TERMINAL_ID_NB_TX_30DAY_WINDOW"]
    )

    data["terminal_risk_1d"] = (
        data["TERMINAL_ID_RISK_1DAY_WINDOW"]
    )

    data["terminal_risk_7d"] = (
        data["TERMINAL_ID_RISK_7DAY_WINDOW"]
    )

    data["terminal_risk_30d"] = (
        data["TERMINAL_ID_RISK_30DAY_WINDOW"]
    )

    # ---------------------------------------------------------
    # Temporal features
    # ---------------------------------------------------------

    data["hour"] = (
        data["TX_DATETIME"].dt.hour
    )

    data["day_of_week"] = (
        data["TX_DATETIME"].dt.dayofweek
    )

    # Cyclic time encoding
    data["hour_sin"] = np.sin(
        2 * np.pi * data["hour"] / 24
    )

    data["hour_cos"] = np.cos(
        2 * np.pi * data["hour"] / 24
    )

    data["day_sin"] = np.sin(
        2 * np.pi * data["day_of_week"] / 7
    )

    data["day_cos"] = np.cos(
        2 * np.pi * data["day_of_week"] / 7
    )

    # ---------------------------------------------------------
    # Combined behavioral risk signals
    # ---------------------------------------------------------

    data["customer_activity_score"] = (
        data["CUSTOMER_ID_NB_TX_1DAY_WINDOW"] * 0.5
        + data["CUSTOMER_ID_NB_TX_7DAY_WINDOW"] * 0.3
        + data["CUSTOMER_ID_NB_TX_30DAY_WINDOW"] * 0.2
    )

    data["terminal_risk_score"] = (
        data["TERMINAL_ID_RISK_1DAY_WINDOW"] * 0.5
        + data["TERMINAL_ID_RISK_7DAY_WINDOW"] * 0.3
        + data["TERMINAL_ID_RISK_30DAY_WINDOW"] * 0.2
    )

    # ---------------------------------------------------------
    # High-value transaction indicator
    # ---------------------------------------------------------

    data["high_value_transaction"] = (
        data["TX_AMOUNT"]
        > data["CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW"] * 3
    ).astype(int)

    # ---------------------------------------------------------
    # Remove infinite values
    # ---------------------------------------------------------

    data = data.replace(
        [np.inf, -np.inf],
        np.nan
    )

    data = data.fillna(0)

    return data