"""
Human-in-the-Loop Pipeline Test

This script runs the full aviation safety triage pipeline
and prints the final outputs including human review decision.
"""

from src.data.loader import load_asrs_csv, extract_record, build_asrs_incident
from src.graph.safety_graph import build_safety_triage_graph
from src.state.safety_state import SafetyTriageState


def run_test(record_index: int):

    print("\n==============================")
    print("Running pipeline test")
    print("==============================\n")

    # 1️⃣ Load dataset
    df = load_asrs_csv("data/asrs.csv")

    # 2️⃣ Extract record
    record = extract_record(df, record_index)

    # 3️⃣ Build validated incident schema
    incident = build_asrs_incident(record)

    # 4️⃣ Build initial state
    state: SafetyTriageState = {
        "incident": incident,
        "trace_id": f"run-{incident.acn}"
    }

    # 5️⃣ Build LangGraph pipeline
    graph = build_safety_triage_graph()

    # 6️⃣ Run pipeline
    final_state = graph.invoke(state)

    # -----------------------------
    # Print results
    # -----------------------------

    print("\n========== INCIDENT ==========")
    print("ACN:", incident.acn)

    print("\n========== SUMMARY ==========")
    print(final_state.get("incident_summary"))

    print("\n========== SEVERITY ==========")
    print(final_state.get("severity"))
    print("Reason:", final_state.get("severity_reason"))

    print("\n========== HUMAN FACTORS ==========")
    print(final_state.get("human_factors"))
    print("Reason:", final_state.get("human_factors_reason"))

    print("\n========== ESCALATION ==========")
    print(final_state.get("escalation_decision"))
    print("Reason:", final_state.get("escalation_reason"))

    print("\n========== HUMAN REVIEW ==========")
    print("Review Required:", final_state.get("human_review_required"))
    print("Reason:", final_state.get("human_review_notes"))

    print("\n===================================\n")


if __name__ == "__main__":

    # Example records to test
    run_test(20)

    # Try another potentially risky record
    run_test(75159)