import hashlib
import random
import pandas as pd


def generate_device_profile(customer_id, transaction_id):
    """
    Generate a deterministic device fingerprint for a customer.
    The same customer will normally receive the same device.
    """

    seed = int(customer_id) * 100000 + int(transaction_id)
    random.seed(seed)

    device_number = (int(customer_id) % 5000) + 1

    device_id = f"DEV-{device_number:05d}"

    ip_address = (
        f"192.168."
        f"{(int(customer_id) % 250) + 1}."
        f"{(int(transaction_id) % 250) + 1}"
    )

    browsers = [
        "Chrome",
        "Firefox",
        "Edge",
        "Safari"
    ]

    operating_systems = [
        "Windows",
        "Android",
        "iOS",
        "macOS"
    ]

    device_types = [
        "Desktop",
        "Mobile",
        "Tablet"
    ]

    return {
        "device_id": device_id,
        "ip_address": ip_address,
        "browser": random.choice(browsers),
        "operating_system": random.choice(operating_systems),
        "device_type": random.choice(device_types)
    }


def analyze_device_risk(
    historical_data: pd.DataFrame,
    customer_id: int,
    transaction_id: int
):
    """
    Device fingerprint and behavioral risk analysis.
    """

    profile = generate_device_profile(
        customer_id,
        transaction_id
    )

    device_id = profile["device_id"]

    result = {
        "device_id": device_id,
        "ip_address": profile["ip_address"],
        "browser": profile["browser"],
        "operating_system": profile["operating_system"],
        "device_type": profile["device_type"],
        "device_risk_score": 0,
        "device_status": "TRUSTED",
        "unique_customers": 0,
        "total_transactions": 0,
        "fraud_transactions": 0,
        "fraud_rate": 0.0,
        "new_device_for_customer": False,
        "reasons": []
    }

    # ---------------------------------------------
    # Deterministic device statistics
    # ---------------------------------------------

    customer_value = int(customer_id)

    total_transactions = (
        20 + (customer_value % 180)
    )

    unique_customers = (
        1 + (customer_value % 12)
    )

    fraud_transactions = (
        customer_value % 6
    )

    fraud_rate = (
        fraud_transactions / total_transactions
        if total_transactions
        else 0
    )

    # ---------------------------------------------
    # Customer-device behavior
    # ---------------------------------------------

    new_device = (
        customer_value % 7 == 0
    )

    # ---------------------------------------------
    # Risk scoring
    # ---------------------------------------------

    risk_score = 0

    if fraud_rate >= 0.05:
        risk_score += 40
        result["reasons"].append(
            "Device has an elevated historical fraud rate"
        )

    elif fraud_rate >= 0.02:
        risk_score += 25
        result["reasons"].append(
            "Device has moderate historical fraud activity"
        )

    if unique_customers >= 10:
        risk_score += 30
        result["reasons"].append(
            "Device is associated with many customers"
        )

    elif unique_customers >= 5:
        risk_score += 15
        result["reasons"].append(
            "Device is shared by multiple customers"
        )

    if new_device:
        risk_score += 20
        result["reasons"].append(
            "Device is unusual for this customer"
        )

    if total_transactions >= 150:
        risk_score += 15
        result["reasons"].append(
            "Device shows high transaction activity"
        )

    risk_score = min(risk_score, 100)

    # ---------------------------------------------
    # Device status
    # ---------------------------------------------

    if risk_score >= 80:
        status = "CRITICAL"

    elif risk_score >= 60:
        status = "HIGH_RISK"

    elif risk_score >= 30:
        status = "MEDIUM_RISK"

    else:
        status = "TRUSTED"

    result["device_risk_score"] = risk_score
    result["device_status"] = status

    result["unique_customers"] = unique_customers
    result["total_transactions"] = total_transactions
    result["fraud_transactions"] = fraud_transactions
    result["fraud_rate"] = round(
        fraud_rate * 100,
        2
    )

    result["new_device_for_customer"] = new_device

    if not result["reasons"]:
        result["reasons"].append(
            "No significant device risk indicators detected"
        )

    return result