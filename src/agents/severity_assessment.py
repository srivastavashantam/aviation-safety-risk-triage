# src/agents/severity_assessment.py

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
# Severity Enum
# -------------------------

class SeverityLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


# -------------------------
# Structured Output Schema
# -------------------------

class SeverityOutput(BaseModel):
    severity: SeverityLevel = Field(
        description="Overall safety severity level"
    )
    reason: str = Field(
        description="Short justification for assigned severity"
    )


# -------------------------
# LLM Setup
# -------------------------

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.1  # even more deterministic
)

parser = PydanticOutputParser(
    pydantic_object=SeverityOutput
)


def severity_assessment_agent(
    state: SafetyTriageState
) -> SafetyTriageState:
    """
    Severity Assessment Agent

    Determines overall safety severity of the incident.
    """

    incident = state["incident"]
    summary = state.get("incident_summary")

    logger.info(
        f"Severity Assessment Agent started for ACN={incident.acn}"
    )

    prompt = f"""
You are an aviation safety risk analyst.

Based on the incident summary below,
assign an overall safety severity.

Severity definitions:
- LOW: Minor deviation, no traffic conflict
- MEDIUM: Loss of separation risk, ATC or communication issues
- HIGH: Immediate safety threat (near mid-air, runway incursion)

Rules:
- Choose ONLY one severity level
- Be conservative (safety-first)
- Respond in VALID JSON ONLY
- Do NOT include schema, explanations, or markdown

Return JSON in this exact format:
{{
  "severity": "LOW | MEDIUM | HIGH",
  "reason": "<short justification>"
}}

Incident Summary:
{summary}
""".strip()

    try:
        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )

        parsed_output = parser.parse(str(response.content)) #yaha pe string mandatory hogi kyunki parser parse karne k liye strictly string expect karta hai

    except Exception as e:
        logger.error(
            "Severity Assessment Agent failed",
            exc_info=True
        )
        raise AgentExecutionError(
            "Severity assessment agent failed",
            error_code="AGENT_002"
        ) from e

    logger.info(
        f"Severity determined for ACN={incident.acn}: "
        f"{parsed_output.severity}"
    )

    # Update state
    state["severity"] = parsed_output.severity.value
    state["severity_reason"] = parsed_output.reason

    return state