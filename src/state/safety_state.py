"""
LangGraph Shared State
Aviation Safety Risk Triage System
"""

# typing utilities
from typing import List, Dict, Any
from typing_extensions import TypedDict

# validated ASRS incident schema
from src.schemas.safety_incident import ASRSIncident


class SafetyTriageState(TypedDict, total=False):
    """
    Shared state flowing through the LangGraph pipeline.

    Important concept:
    ------------------
    `total=False` means all fields are OPTIONAL.

    Why?

    Because agents progressively fill the state.

    Example pipeline flow:

        Initial state
        ↓
        IncidentUnderstandingAgent
        ↓
        SeverityAgent
        ↓
        HumanFactorsAgent
        ↓
        EscalationAgent

    Each agent reads existing fields and adds new ones.
    """

    # ====================================================
    # INPUT DATA (Pipeline Entry)
    # ====================================================

    # Validated ASRS incident object
    # Comes from data loader + schema validation
    incident: ASRSIncident

    # Unique run identifier (test_miner)
    # Useful for debugging, logging and tracing
    trace_id: str

    # ====================================================
    # AGENT 1 OUTPUT
    # Incident Understanding Agent
    # ====================================================

    # Short factual summary of incident narrative
    incident_summary: str

    # ====================================================
    # AGENT 2 OUTPUT
    # Severity Assessment Agent
    # ====================================================

    # Overall incident severity classification
    # Expected values:
    #   LOW
    #   MEDIUM
    #   HIGH
    severity: str

    # Reason explaining severity decision
    severity_reason: str

    # ====================================================
    # AGENT 3 OUTPUT
    # Human Factors Analysis Agent
    # ====================================================

    # List of detected human factors
    # Example:
    #   ["ATC_ERROR", "COMMUNICATION_BREAKDOWN"]
    human_factors: List[str]

    # Explanation of detected human factors
    human_factors_reason: str

    # ====================================================
    # AGENT 4 OUTPUT
    # Escalation Decision Agent
    # ====================================================

    # Final escalation decision
    # Possible values:
    #   NONE
    #   REVIEW
    #   IMMEDIATE_ESCALATION
    escalation_decision: str

    # Explanation for escalation decision
    escalation_reason: str

    # ---------------------------
    # Human-in-the-Loop
    # ---------------------------

    human_review_required: bool
    human_review_notes: str

    # =========================
    # Human Analyst Feedback
    # =========================

    analyst_decision: str
    analyst_notes: str

    # ====================================================
    # SYSTEM / DEBUGGING
    # ====================================================

    # Any errors encountered during agent execution
    errors: List[str]

    # Optional system metadata
    # Example:
    #   execution_time
    #   model_name
    #   agent_versions
    metadata: Dict[str, Any]