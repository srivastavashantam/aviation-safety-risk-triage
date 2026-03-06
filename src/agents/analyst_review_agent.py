from src.state.safety_state import SafetyTriageState
from src.logging.logger import get_logger
from src.utils.audit_logger import log_safety_decision

logger = get_logger(__name__)


def analyst_review_agent(state: SafetyTriageState) -> SafetyTriageState:

    incident = state.get("incident")

    if incident is None:
        logger.error("Incident missing in state")
        return state

    review_required = state.get("human_review_required", False)

    if not review_required:
        state["analyst_decision"] = "NO_ACTION"
        state["analyst_notes"] = ""
        return state

    print("\n===================================")
    print("⚠ HUMAN ANALYST REVIEW REQUIRED")
    print("===================================\n")

    print("ACN:", incident.acn)
    print("Severity:", state.get("severity"))
    print("Escalation:", state.get("escalation_decision"))
    print("Human Factors:", state.get("human_factors"))

    print("\nIncident Summary:")
    print(state.get("incident_summary"))

    print("\nAnalyst Decision Options:")
    print("1 → APPROVE_ESCALATION")
    print("2 → REJECT_ESCALATION")

    choice = input("\nEnter decision (1/2): ")

    if choice == "1":
        decision = "APPROVE_ESCALATION"
    else:
        decision = "REJECT_ESCALATION"

    notes = input("\nEnter analyst notes: ")

    state["analyst_decision"] = decision
    state["analyst_notes"] = notes

    logger.info(
        f"Analyst decision recorded for ACN={incident.acn}: {decision}"
    )

    # write audit log
    log_safety_decision(state)

    return state