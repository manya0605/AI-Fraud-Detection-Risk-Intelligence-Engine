# ============================================================
# UNIFIED RISK INTELLIGENCE ENGINE
# ============================================================


def calculate_unified_risk(
    fraud_probability,
    behavioral_risk,
    sequence_risk,
    device_risk,
    location_risk
):
    """
    Combine all fraud intelligence signals into one
    explainable 0-100 risk score.
    """

    # --------------------------------------------------------
    # Normalize ML probability
    # --------------------------------------------------------

    ml_score = fraud_probability * 100

    # --------------------------------------------------------
    # Weighted risk model
    #
    # ML              = 35%
    # Behavioral      = 20%
    # Sequence        = 15%
    # Device          = 10%
    # Location        = 20%
    # --------------------------------------------------------

    weighted_score = (
        (ml_score * 0.35)
        + (behavioral_risk * 0.20)
        + (sequence_risk * 0.15)
        + (device_risk * 0.10)
        + (location_risk * 0.20)
    )

    # Keep score between 0 and 100
    final_score = min(
        max(weighted_score, 0),
        100
    )

    final_score = round(
        final_score
    )

    # --------------------------------------------------------
    # Severity
    # --------------------------------------------------------

    if final_score >= 80:
        severity = "CRITICAL"

    elif final_score >= 60:
        severity = "HIGH"

    elif final_score >= 30:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    # --------------------------------------------------------
    # Decision
    # --------------------------------------------------------

    if final_score >= 80:
        decision = "BLOCK"

    elif final_score >= 50:
        decision = "REVIEW"

    else:
        decision = "ALLOW"

    # --------------------------------------------------------
    # Risk contributors
    # --------------------------------------------------------

    contributors = {
        "machine_learning": round(
            ml_score,
            2
        ),

        "behavioral": round(
            behavioral_risk,
            2
        ),

        "sequence": round(
            sequence_risk,
            2
        ),

        "device": round(
            device_risk,
            2
        ),

        "location": round(
            location_risk,
            2
        )
    }

    # --------------------------------------------------------
    # Identify strongest risk signals
    # --------------------------------------------------------

    sorted_contributors = sorted(
        contributors.items(),
        key=lambda x: x[1],
        reverse=True
    )

    top_contributors = [
        {
            "signal": name,
            "score": score
        }
        for name, score in sorted_contributors[:3]
    ]

    # --------------------------------------------------------
    # Explainability
    # --------------------------------------------------------

    reasons = []

    if ml_score >= 70:
        reasons.append(
            "Machine learning model indicates "
            "high fraud probability"
        )

    if behavioral_risk >= 60:
        reasons.append(
            "Behavioral transaction patterns "
            "indicate elevated risk"
        )

    if sequence_risk >= 60:
        reasons.append(
            "Suspicious transaction sequence detected"
        )

    if device_risk >= 60:
        reasons.append(
            "Device intelligence indicates "
            "elevated risk"
        )

    if location_risk >= 60:
        reasons.append(
            "Location intelligence indicates "
            "suspicious geographic behavior"
        )

    if not reasons:
        reasons.append(
            "No major risk indicators detected"
        )

    return {
        "final_risk_score": final_score,
        "severity": severity,
        "decision": decision,
        "risk_contributors": contributors,
        "top_risk_signals": top_contributors,
        "explanation": reasons
    }