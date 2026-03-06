"""
Test Script: ASRS High Risk Miner + Agent Pipeline

Ye script:
1. ASRS dataset load karti hai
2. High-risk incidents detect karti hai
3. Un incidents par AI triage pipeline run karti hai
4. Results print karti hai
"""

# -------------------------
# Imports
# -------------------------

from src.data.loader import (
    load_asrs_csv,
    extract_record,
    build_asrs_incident
)

from src.utils.asrs_miner import find_high_risk_records

from src.graph.safety_graph import build_safety_triage_graph


# -------------------------
# Step 1 — Load Dataset
# -------------------------

print("\nLoading ASRS dataset...\n")

df = load_asrs_csv("data/asrs.csv")


# -------------------------
# Step 2 — Mine High Risk Incidents
# -------------------------

print("\nScanning dataset for high-risk incidents...\n")

high_risk_records = find_high_risk_records(
    df,
    limit=3   # testing ke liye small limit
)

print("High Risk Records Found:\n")
print(high_risk_records)


# -------------------------
# Step 3 — Build Agent Graph
# -------------------------

print("\nBuilding safety triage graph...\n")

graph = build_safety_triage_graph()


# -------------------------
# Step 4 — Run Pipeline
# -------------------------

for item in high_risk_records:

    print("\n==============================")

    row_index = item["row_index"]
    risk_score = item["risk_score"]

    # Extract raw dataset record
    record = extract_record(df, row_index)

    # Build validated schema
    incident = build_asrs_incident(record)

    # Create LangGraph state
    from src.state.safety_state import SafetyTriageState

    state: SafetyTriageState = {
        "incident": incident,
        "trace_id": f"run-{incident.acn}"
    }

    final_state = graph.invoke(state)

    # -------------------------
    # Print Results
    # -------------------------

    print(f"ACN: {incident.acn}")
    print(f"Risk Score: {risk_score}")

    print("\nSeverity:", final_state.get("severity"))
    print("Severity Reason:", final_state.get("severity_reason"))

    print("\nHuman Factors:", final_state.get("human_factors"))
    print("Human Factors Reason:", final_state.get("human_factors_reason"))

    print("\nEscalation Decision:", final_state.get("escalation_decision"))
    print("Escalation Reason:", final_state.get("escalation_reason"))

    print("\nIncident Summary:\n")
    print(final_state.get("incident_summary"))

    print("\n==============================\n")


print("\nPipeline test completed.\n")