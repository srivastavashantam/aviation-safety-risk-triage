"""
Advanced Pipeline Evaluation

Runs the aviation safety triage pipeline on multiple incidents
and collects system-level evaluation metrics.
"""

import time
from collections import Counter

from src.data.loader import load_asrs_csv, extract_record, build_asrs_incident
from src.graph.safety_graph import build_safety_triage_graph
from src.state.safety_state import SafetyTriageState


def evaluate_pipeline(sample_size: int = 100):

    print("\nLoading ASRS dataset...")

    df = load_asrs_csv("data/asrs.csv")

    graph = build_safety_triage_graph()

    # -------------------------
    # Metric collectors
    # -------------------------

    severity_counter = Counter()
    escalation_counter = Counter()
    human_factor_counter = Counter()

    total_processing_time = 0
    processed = 0
    errors = 0

    high_severity_count = 0
    high_severity_escalated = 0

    # -------------------------
    # Main evaluation loop
    # -------------------------

    for idx in range(sample_size):

        try:

            start = time.time()

            record = extract_record(df, idx)
            incident = build_asrs_incident(record)

            state: SafetyTriageState = {
                "incident": incident,
                "trace_id": f"eval-{incident.acn}"
            }

            final_state = graph.invoke(state)

            end = time.time()

            latency = end - start
            total_processing_time += latency

            # -------------------------
            # Collect outputs
            # -------------------------

            severity = final_state.get("severity", "UNKNOWN")
            escalation = final_state.get("escalation_decision", "UNKNOWN")
            human_factors = final_state.get("human_factors", [])

            severity_counter[severity] += 1
            escalation_counter[escalation] += 1

            for hf in human_factors:
                human_factor_counter[hf] += 1

            # High severity tracking
            if severity == "HIGH":

                high_severity_count += 1

                if escalation == "IMMEDIATE_ESCALATION":
                    high_severity_escalated += 1

            processed += 1

        except Exception as e:

            print(f"Error processing record {idx}: {e}")
            errors += 1

    # -------------------------
    # Derived metrics
    # -------------------------

    escalation_rate = 0
    if processed > 0:
        escalation_rate = (
            escalation_counter["REVIEW"]
            + escalation_counter["IMMEDIATE_ESCALATION"]
        ) / processed * 100

    failure_rate = 0
    if sample_size > 0:
        failure_rate = errors / sample_size * 100

    avg_latency = 0
    if processed > 0:
        avg_latency = total_processing_time / processed

    high_severity_accuracy = 0
    if high_severity_count > 0:
        high_severity_accuracy = (
            high_severity_escalated / high_severity_count * 100
        )

    # -------------------------
    # Print evaluation report
    # -------------------------

    print("\n====================================")
    print("AVIATION SAFETY TRIAGE EVALUATION")
    print("====================================\n")

    print("Total Incidents Processed:", processed)
    print("Errors:", errors)
    print(f"Failure Rate: {failure_rate:.2f}%")

    print("\n----- Severity Distribution -----")

    for k, v in severity_counter.items():
        print(f"{k}: {v}")

    print("\n----- Escalation Decisions -----")

    for k, v in escalation_counter.items():
        print(f"{k}: {v}")

    print(f"\nEscalation Rate: {escalation_rate:.2f}%")

    print("\n----- High Severity Escalation -----")

    print("HIGH incidents:", high_severity_count)
    print("Escalated:", high_severity_escalated)
    print(f"Accuracy: {high_severity_accuracy:.2f}%")

    print("\n----- Human Factors Distribution -----")

    for k, v in human_factor_counter.items():
        print(f"{k}: {v}")

    print(f"\nAverage Processing Time: {avg_latency:.2f} sec/incident")

    print("\n====================================\n")


if __name__ == "__main__":

    evaluate_pipeline(sample_size=100)