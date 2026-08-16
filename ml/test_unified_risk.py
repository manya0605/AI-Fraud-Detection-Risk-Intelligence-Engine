from unified_risk_engine import calculate_unified_risk


result = calculate_unified_risk(

    fraud_probability=0.6324,

    behavioral_risk=85,

    sequence_risk=60,

    device_risk=0,

    location_risk=90
)


print("\n===================================")
print(" UNIFIED RISK INTELLIGENCE")
print("===================================\n")

print(
    f"Final Risk Score: "
    f"{result['final_risk_score']}/100"
)

print(
    f"Severity: "
    f"{result['severity']}"
)

print(
    f"Decision: "
    f"{result['decision']}"
)

print("\nRisk Contributors:")

for signal, score in result[
    "risk_contributors"
].items():

    print(
        f"  • {signal}: {score}"
    )

print("\nTop Risk Signals:")

for item in result[
    "top_risk_signals"
]:

    print(
        f"  • {item['signal']}: "
        f"{item['score']}"
    )

print("\nExplanation:")

for reason in result[
    "explanation"
]:

    print(
        f"  • {reason}"
    )

print(
    "\n==================================="
)