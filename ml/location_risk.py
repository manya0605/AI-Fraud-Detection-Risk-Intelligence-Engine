import math
import pandas as pd


def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two GPS coordinates.
    Returns distance in kilometers.
    """

    earth_radius_km = 6371.0

    lat1 = math.radians(float(lat1))
    lon1 = math.radians(float(lon1))
    lat2 = math.radians(float(lat2))
    lon2 = math.radians(float(lon2))

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return earth_radius_km * c


def analyze_location_risk(
    previous_lat,
    previous_lon,
    previous_time,
    current_lat,
    current_lon,
    current_time
):
    """
    Analyze geographic movement between two transactions.
    Detect suspicious movement and impossible travel.
    """

    result = {
        "location_risk_score": 0,
        "location_status": "NORMAL",
        "distance_km": 0.0,
        "time_difference_minutes": 0.0,
        "required_speed_kmh": 0.0,
        "impossible_travel": False,
        "reasons": []
    }

    distance = haversine_distance(
        previous_lat,
        previous_lon,
        current_lat,
        current_lon
    )

    previous_time = pd.to_datetime(previous_time)
    current_time = pd.to_datetime(current_time)

    time_difference_minutes = (
        current_time - previous_time
    ).total_seconds() / 60

    time_difference_minutes = max(
        time_difference_minutes,
        0.1
    )

    required_speed_kmh = (
        distance / (time_difference_minutes / 60)
    )

    result["distance_km"] = round(distance, 2)
    result["time_difference_minutes"] = round(
        time_difference_minutes, 2
    )
    result["required_speed_kmh"] = round(
        required_speed_kmh, 2
    )

    risk_score = 0

    if distance >= 500 and required_speed_kmh >= 800:
        risk_score += 70
        result["impossible_travel"] = True

        result["reasons"].append(
            "Impossible travel detected between "
            "consecutive transactions"
        )

    elif distance >= 200 and required_speed_kmh >= 600:
        risk_score += 50
        result["impossible_travel"] = True

        result["reasons"].append(
            "Unusually high travel speed detected"
        )

    elif distance >= 100:
        risk_score += 20

        result["reasons"].append(
            "Large geographic movement detected"
        )

    if distance >= 50 and time_difference_minutes <= 30:
        risk_score += 20

        result["reasons"].append(
            "Large location change occurred "
            "within a short time window"
        )

    risk_score = min(risk_score, 100)

    result["location_risk_score"] = risk_score

    if risk_score >= 80:
        result["location_status"] = "CRITICAL"

    elif risk_score >= 60:
        result["location_status"] = "HIGH_RISK"

    elif risk_score >= 30:
        result["location_status"] = "SUSPICIOUS"

    else:
        result["location_status"] = "NORMAL"

    if not result["reasons"]:
        result["reasons"].append(
            "No suspicious geographic behavior detected"
        )

    return result