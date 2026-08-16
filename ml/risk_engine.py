import pandas as pd


# ============================================================
# RISK INTELLIGENCE ENGINE
# ============================================================

def calculate_risk(
    transaction: pd.Series,
    fraud_probability: float,
    sequence_result=None
):
    """
    Combines ML probability with behavioral signals
    to produce a 0-100 risk score.
    """

    reasons = []
    risk_points = 0

    # --------------------------------------------------------
    # ML RISK
    # --------------------------------------------------------

    ml_score = fraud_probability * 60

    risk_points += ml_score

    if fraud_probability >= 0.80:
        reasons.append(
            "Machine learning model detected a high "
            "probability of fraud"
        )

    elif fraud_probability >= 0.50:
        reasons.append(
            "Machine learning model detected elevated "
            "fraud probability"
        )

    # --------------------------------------------------------
    # TRANSACTION AMOUNT
    # --------------------------------------------------------

    amount_ratio = transaction[
        "customer_amount_deviation_30d"
    ]

    if amount_ratio >= 5:
        risk_points += 15

        reasons.append(
            "Transaction amount is extremely unusual "
            "for this customer"
        )

    elif amount_ratio >= 3:
        risk_points += 10

        reasons.append(
            "Transaction amount is significantly higher "
            "than the customer's normal spending"
        )

    elif amount_ratio >= 2:
        risk_points += 5

        reasons.append(
            "Transaction amount is above the customer's "
            "normal spending pattern"
        )

    # --------------------------------------------------------
    # TERMINAL RISK
    # --------------------------------------------------------

    terminal_risk = transaction[
        "terminal_risk_score"
    ]

    if terminal_risk >= 0.70:
        risk_points += 15

        reasons.append(
            "Terminal has a high historical risk level"
        )

    elif terminal_risk >= 0.40:
        risk_points += 8

        reasons.append(
            "Terminal shows elevated historical risk"
        )

    # --------------------------------------------------------
    # CUSTOMER VELOCITY
    # --------------------------------------------------------

    customer_velocity = transaction[
        "customer_velocity_1d"
    ]

    if customer_velocity >= 15:
        risk_points += 10

        reasons.append(
            "Unusually high transaction velocity detected"
        )

    elif customer_velocity >= 8:
        risk_points += 5

        reasons.append(
            "Elevated transaction velocity detected"
        )

    # --------------------------------------------------------
    # NIGHT TRANSACTION
    # --------------------------------------------------------

    if transaction[
        "TX_DURING_NIGHT"
    ] == 1:

        risk_points += 3

        reasons.append(
            "Transaction occurred during unusual night hours"
        )

    # --------------------------------------------------------
    # WEEKEND TRANSACTION
    # --------------------------------------------------------

    if transaction[
        "TX_DURING_WEEKEND"
    ] == 1:

        risk_points += 2

        reasons.append(
            "Transaction occurred during the weekend"
        )

    # --------------------------------------------------------
    # HIGH VALUE FLAG
    # --------------------------------------------------------

    if transaction[
        "high_value_transaction"
    ] == 1:

        risk_points += 8

        reasons.append(
            "Transaction is significantly above "
            "the customer's normal value"
        )

    # --------------------------------------------------------
    # TRANSACTION SEQUENCE RISK
    # --------------------------------------------------------

    if sequence_result:

        sequence_score = sequence_result[
            "sequence_risk_score"
        ]

        if sequence_score >= 70:

            risk_points += 15

            reasons.append(
                "High-risk transaction sequence detected"
            )

        elif sequence_score >= 30:

            risk_points += 8

            reasons.append(
                "Suspicious transaction sequence detected"
            )

    # --------------------------------------------------------
    # LIMIT SCORE
    # --------------------------------------------------------

    risk_score = min(
        round(risk_points),
        100
    )

    # --------------------------------------------------------
    # SEVERITY
    # --------------------------------------------------------

    if risk_score >= 80:

        severity = "CRITICAL"

    elif risk_score >= 60:

        severity = "HIGH"

    elif risk_score >= 35:

        severity = "MEDIUM"

    else:

        severity = "LOW"

    # --------------------------------------------------------
    # DECISION
    # --------------------------------------------------------

    if risk_score >= 80:

        decision = "BLOCK"

    elif risk_score >= 60:

        decision = "REVIEW"

    else:

        decision = "ALLOW"

    # --------------------------------------------------------
    # REMOVE DUPLICATES
    # --------------------------------------------------------

    reasons = list(
        dict.fromkeys(reasons)
    )

    # --------------------------------------------------------
    # RESULT
    # --------------------------------------------------------

    return {
        "risk_score": risk_score,
        "severity": severity,
        "decision": decision,
        "reasons": reasons
    }