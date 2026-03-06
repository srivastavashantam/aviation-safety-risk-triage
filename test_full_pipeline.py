"""
Full Pipeline Test

Runs the complete Aviation Safety Risk Triage system:

Loader
↓
Schema validation
↓
LangGraph agent pipeline
↓
Human review
↓
Analyst feedback
↓
Audit logging
"""

from src.data.loader import load_asrs_csv, extract_record, build_asrs_incident
from src.graph.safety_graph import build_safety_triage_graph
from src.state.safety_state import SafetyTriageState


def run_pipeline(record_index: int):

    print("\n========================================")
    print("AVIATION SAFETY TRIAGE PIPELINE TEST")
    print("========================================\n")

    # 1️⃣ Load dataset
    print("Loading ASRS dataset...\n")
    df = load_asrs_csv("data/asrs.csv")

    # 2️⃣ Extract record
    print(f"Selecting record index: {record_index}\n")
    record = extract_record(df, record_index)

    # 3️⃣ Build schema
    print("Building validated incident schema...\n")
    incident = build_asrs_incident(record)

    # 4️⃣ Initial state
    state: SafetyTriageState = {
        "incident": incident,
        "trace_id": f"run-{incident.acn}"
    }

    # 5️⃣ Build graph
    print("Building safety triage graph...\n")
    graph = build_safety_triage_graph()

    # 6️⃣ Run pipeline
    print("Running pipeline...\n")
    final_state = graph.invoke(state)

    # ============================
    # Print outputs
    # ============================

    print("\n==============================")
    print("PIPELINE OUTPUT")
    print("==============================")

    print("\nACN:", incident.acn)

    print("\n----- INCIDENT SUMMARY -----")
    print(final_state.get("incident_summary"))

    print("\n----- SEVERITY -----")
    print("Level:", final_state.get("severity"))
    print("Reason:", final_state.get("severity_reason"))

    print("\n----- HUMAN FACTORS -----")
    print(final_state.get("human_factors"))
    print("Reason:", final_state.get("human_factors_reason"))

    print("\n----- ESCALATION DECISION -----")
    print("Decision:", final_state.get("escalation_decision"))
    print("Reason:", final_state.get("escalation_reason"))

    print("\n----- HUMAN REVIEW -----")
    print("Required:", final_state.get("human_review_required"))
    print("Notes:", final_state.get("human_review_notes"))

    print("\n----- ANALYST DECISION -----")
    print("Decision:", final_state.get("analyst_decision"))
    print("Notes:", final_state.get("analyst_notes"))

    print("\n================================")
    print("Pipeline execution complete")
    print("================================\n")

    print("Audit log written to:")
    print("audit_logs/safety_decisions.jsonl\n")


if __name__ == "__main__":

    # Test with normal incident
    run_pipeline(20)

    # Test with high-risk incident
    run_pipeline(75159)