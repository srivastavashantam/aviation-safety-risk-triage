from src.state.safety_state import SafetyTriageState
from src.logging.logger import get_logger

logger = get_logger(__name__)


def human_review_gate_agent(state: SafetyTriageState) -> SafetyTriageState:
    """
    Human-in-the-loop gate.

    Determines whether a human safety analyst
    should review the incident.
    """

    incident = state.get("incident")

    if incident is None:
        logger.warning("Incident missing from state")
        return state

    severity = state.get("severity")
    escalation = state.get("escalation_decision")
    human_factors = state.get("human_factors", [])

    logger.info(
        f"Human Review Gate evaluating ACN={incident.acn}"
    )

    review_required = False
    reason = ""

    # Rule 1 — HIGH severity
    if severity == "HIGH":
        review_required = True
        reason = "High severity incident"

    # Rule 2 — immediate escalation
    if escalation == "IMMEDIATE_ESCALATION":
        review_required = True
        reason = "Immediate escalation triggered"

    # Rule 3 — multiple human factors
    if len(human_factors) >= 2:
        review_required = True
        reason = "Multiple human factors detected"

    state["human_review_required"] = review_required
    state["human_review_notes"] = reason

    if review_required:
        logger.info(
            f"Human review required for ACN={incident.acn}"
        )

    return state