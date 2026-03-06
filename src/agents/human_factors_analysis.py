# src/agents/human_factors_analysis.py

from enum import Enum
from typing import List

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

from src.logging.logger import get_logger
from src.state.safety_state import SafetyTriageState
from src.exceptions.base import AgentExecutionError

logger = get_logger(__name__)


# -------------------------
# Human Factors Enum
# -------------------------

class HumanFactor(str, Enum):
    COMMUNICATION_BREAKDOWN = "COMMUNICATION_BREAKDOWN"
    ATC_ERROR = "ATC_ERROR"
    CREW_WORKLOAD = "CREW_WORKLOAD"
    SITUATIONAL_AWARENESS = "SITUATIONAL_AWARENESS"
    PROCEDURAL_DEVIATION = "PROCEDURAL_DEVIATION"
    FATIGUE = "FATIGUE"
    NONE_IDENTIFIED = "NONE_IDENTIFIED"


# -------------------------
# Structured Output Schema
# -------------------------

class HumanFactorsOutput(BaseModel):
    factors: List[HumanFactor] = Field(
        description="List of identified human factors"
    )
    reason: str = Field(
        description="Short justification for selected factors"
    )


# -------------------------
# LLM Setup
# -------------------------

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0.1
)

parser = PydanticOutputParser(
    pydantic_object=HumanFactorsOutput
)


def human_factors_agent(
    state: SafetyTriageState
) -> SafetyTriageState:
    """
    Human Factors Analysis Agent

    Identifies human-factor contributors in the incident.
    """

    incident = state["incident"]
    summary = state.get("incident_summary")

    logger.info(
        f"Human Factors Agent started for ACN={incident.acn}"
    )

    prompt = f"""
You are an aviation human factors analyst.

Analyze the incident summary below and identify
human-factor contributors.

Allowed factors (choose all that apply):
- COMMUNICATION_BREAKDOWN
- ATC_ERROR
- CREW_WORKLOAD
- SITUATIONAL_AWARENESS
- PROCEDURAL_DEVIATION
- FATIGUE
- NONE_IDENTIFIED

Rules:
- Use ONLY the allowed factors
- Multiple factors allowed
- If no human factors are evident, return ONLY NONE_IDENTIFIED
- Respond in VALID JSON ONLY
- Do NOT include explanations outside JSON

Return JSON in this exact format:
{{
  "factors": ["FACTOR_1", "FACTOR_2"],
  "reason": "<short justification>"
}}

Incident Summary:
{summary}

{parser.get_format_instructions()}
""".strip()

    try:
        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )
        parsed = parser.parse(str(response.content))

    except Exception as e:
        logger.error(
            "Human Factors Agent failed",
            exc_info=True
        )
        raise AgentExecutionError(
            "Human factors agent failed",
            error_code="AGENT_003"
        ) from e

    logger.info(
        f"Human factors identified for ACN={incident.acn}: "
        f"{[f.value for f in parsed.factors]}"
    )

    # Update state
    state["human_factors"] = [f.value for f in parsed.factors]
    state["human_factors_reason"] = parsed.reason

    return state