from location_risk import analyze_location_risk


result = analyze_location_risk(
    # Previous transaction — Bengaluru
    previous_lat=12.9716,
    previous_lon=77.5946,
    previous_time="2026-08-11 10:00:00",

    # Current transaction — Delhi
    current_lat=28.6139,
    current_lon=77.2090,
    current_time="2026-08-11 10:08:00"
)


print("\n===================================")
print(" LOCATION RISK INTELLIGENCE")
print("===================================\n")

print("Previous Location: Bengaluru")
print("Current Location:  Delhi")

print(f"\nDistance: {result['distance_km']} km")
print(
    f"Time Difference: "
    f"{result['time_difference_minutes']} minutes"
)
print(
    f"Required Speed: "
    f"{result['required_speed_kmh']} km/h"
)
print(
    f"Risk Score: "
    f"{result['location_risk_score']}/100"
)
print(
    f"Status: "
    f"{result['location_status']}"
)
print(
    f"Impossible Travel: "
    f"{result['impossible_travel']}"
)

print("\nReasons:")

for reason in result["reasons"]:
    print(f"  • {reason}")

print("\n===================================")