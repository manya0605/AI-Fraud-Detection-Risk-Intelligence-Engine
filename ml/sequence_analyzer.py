import pandas as pd


def analyze_transaction_sequence(
    customer_transactions: pd.DataFrame,
    current_amount: float
):
    """
    Detects suspicious transaction patterns
    using the customer's recent transaction sequence.
    """

    if customer_transactions.empty:
        return {
            "sequence_risk_score": 0,
            "pattern": "INSUFFICIENT_HISTORY",
            "alert": False,
            "reasons": []
        }

    transactions = customer_transactions.copy()

    transactions = transactions.sort_values(
        "TX_DATETIME"
    )

    amounts = transactions[
        "TX_AMOUNT"
    ].astype(float)

    reasons = []
    score = 0

    # --------------------------------------------------------
    # RECENT TRANSACTION HISTORY
    # --------------------------------------------------------

    recent_amounts = amounts.tail(5)

    average_recent = recent_amounts.mean()

    maximum_recent = recent_amounts.max()

    # --------------------------------------------------------
    # AMOUNT SPIKE
    # --------------------------------------------------------

    if average_recent > 0:

        amount_ratio = (
            current_amount /
            average_recent
        )

    else:

        amount_ratio = 1

    if amount_ratio >= 10:

        score += 45

        reasons.append(
            "Transaction amount is more than "
            "10x the recent customer average"
        )

    elif amount_ratio >= 5:

        score += 30

        reasons.append(
            "Large transaction spike detected "
            "compared with recent activity"
        )

    elif amount_ratio >= 3:

        score += 20

        reasons.append(
            "Transaction amount is significantly "
            "higher than recent activity"
        )

    # --------------------------------------------------------
    # RAPID TRANSACTION PATTERN
    # --------------------------------------------------------

    if len(transactions) >= 2:

        timestamps = pd.to_datetime(
            transactions["TX_DATETIME"]
        )

        time_difference = (
            timestamps.diff()
            .dt.total_seconds()
            .dropna()
        )

        if len(time_difference) > 0:

            minimum_gap = time_difference.min()

            if minimum_gap <= 60:

                score += 20

                reasons.append(
                    "Multiple transactions occurred "
                    "within one minute"
                )

            elif minimum_gap <= 300:

                score += 10

                reasons.append(
                    "Rapid transaction sequence detected"
                )

    # --------------------------------------------------------
    # REPEATED AMOUNT PATTERN
    # --------------------------------------------------------

    if len(recent_amounts) >= 3:

        repeated_count = (
            recent_amounts
            .round(2)
            .value_counts()
            .iloc[0]
        )

        if repeated_count >= 3:

            score += 10

            reasons.append(
                "Repeated transaction amount pattern detected"
            )

    # --------------------------------------------------------
    # SUDDEN HIGH-VALUE TRANSACTION
    # --------------------------------------------------------

    if (
        maximum_recent > 0
        and current_amount > maximum_recent * 3
    ):

        score += 15

        reasons.append(
            "Current transaction is significantly "
            "higher than recent maximum"
        )

    # --------------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------------

    score = min(
        score,
        100
    )

    alert = score >= 30

    if score >= 70:

        pattern = "HIGH_RISK_SEQUENCE"

    elif score >= 30:

        pattern = "SUSPICIOUS_SEQUENCE"

    else:

        pattern = "NORMAL_SEQUENCE"

    return {

        "sequence_risk_score": score,

        "pattern": pattern,

        "alert": alert,

        "recent_average_amount":
            round(
                float(average_recent),
                2
            ),

        "current_amount_ratio":
            round(
                float(amount_ratio),
                2
            ),

        "reasons":
            list(
                dict.fromkeys(reasons)
            )
    }