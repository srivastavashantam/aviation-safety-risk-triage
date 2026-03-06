"""
Safety Audit Logger

Stores full decision trace for each aviation incident
processed by the safety triage pipeline.

This enables:

- decision traceability
- human oversight
- regulatory compliance
- system evaluation
"""

import json
from datetime import datetime
from pathlib import Path

from src.state.safety_state import SafetyTriageState


# location of audit log file
AUDIT_LOG_PATH = Path("audit_logs/safety_decisions.jsonl")


def log_safety_decision(state: SafetyTriageState) -> None:
    """
    Write a safety decision record to audit log.
    """

    incident = state.get("incident")

    if incident is None:
        return

    record = {

        "timestamp": datetime.utcnow().isoformat(),

        "trace_id": state.get("trace_id"),

        "acn": incident.acn,

        "severity": state.get("severity"),

        "severity_reason": state.get("severity_reason"),

        "human_factors": state.get("human_factors"),

        "human_factors_reason": state.get("human_factors_reason"),

        "escalation_decision": state.get("escalation_decision"),

        "escalation_reason": state.get("escalation_reason"),

        "human_review_required": state.get("human_review_required"),

        "human_review_notes": state.get("human_review_notes"),

        "analyst_decision": state.get("analyst_decision"),

        "analyst_notes": state.get("analyst_notes"),
    }

    # ensure folder exists
    AUDIT_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    # append record
    with open(AUDIT_LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")