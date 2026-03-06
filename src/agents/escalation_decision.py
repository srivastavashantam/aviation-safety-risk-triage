# src/agents/escalation_decision.py

from enum import Enum

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

from src.logging.logger import get_logger
from src.state.safety_state import SafetyTriageState
from src.exceptions.base import AgentExecutionError

logger = get_logger(__name__)


# -------------------------
# Escalation Enum
# -------------------------

class EscalationLevel(str, Enum):
    NO_ACTION = "NO_ACTION"
    REVIEW = "REVIEW"
    IMMEDIATE_ESCALATION = "IMMEDIATE_ESCALATION"


# -------------------------
# Structured Output
# -------------------------

class EscalationOutput(BaseModel):
    decision: EscalationLevel = Field(
        description="Final escalation decision"
    )
    reason: str = Field(
        description="Short justification for the decision"
    )


# -------------------------
# LLM Setup
# -------------------------

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.1
)

parser = PydanticOutputParser(
    pydantic_object=EscalationOutput
)


def escalation_decision_agent(
    state: SafetyTriageState
) -> SafetyTriageState:
    """
    Escalation Decision Agent

    Produces final triage decision based on
    severity and human factors.
    """

    incident = state["incident"]
    severity = state.get("severity")
    human_factors = state.get("human_factors", [])

    logger.info(
        f"Escalation Agent started for ACN={incident.acn}"
    )

    prompt = f"""
You are an aviation safety triage decision system.

Inputs:
- Severity: {severity}
- Human Factors: {human_factors}

Decision rules:
- LOW severity with no significant human factors → NO_ACTION
- MEDIUM severity or presence of human factors → REVIEW
- HIGH severity → IMMEDIATE_ESCALATION

Rules:
- Choose ONLY one decision
- Be conservative and safety-first
- Respond in VALID JSON ONLY
- Do NOT include markdown or extra text

Return JSON in this exact format:
{{
  "decision": "NO_ACTION | REVIEW | IMMEDIATE_ESCALATION",
  "reason": "<short justification>"
}}
""".strip()

    try:
        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )

        parsed = parser.parse(str(response.content))

    except Exception as e:
        logger.error(
            "Escalation Decision Agent failed",
            exc_info=True
        )
        raise AgentExecutionError(
            "Escalation decision agent failed",
            error_code="AGENT_004"
        ) from e

    logger.info(
        f"Escalation decision for ACN={incident.acn}: "
        f"{parsed.decision.value}"
    )

    # Update state
    state["escalation_decision"] = parsed.decision.value
    state["escalation_reason"] = parsed.reason

    return state