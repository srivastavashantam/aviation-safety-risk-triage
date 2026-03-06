# LangChain ka OpenAI wrapper import kar rahe hain
# Ye LLM (ChatGPT-type models) se baat karne ke kaam aata hai
from langchain_openai import ChatOpenAI

# LangChain ka HumanMessage import
# Ye batata hai ki message "human role" se aa raha hai
from langchain_core.messages import HumanMessage


# Apna centralized logger import kar rahe hain
# Ye console + file dono jagah logs likhega
from src.logging.logger import get_logger

# LangGraph ka shared state import
# Ye state agents ke beech pass hoti hai
from src.state.safety_state import SafetyTriageState

# Custom agent execution error import
# Agent fail hone par ye raise hoga
from src.exceptions.base import AgentExecutionError


# Is module ke liye logger initialize
# __name__ se pata chalta hai log kis agent se aa raha hai
logger = get_logger(__name__)


# -------------------------
# LLM Initialization
# -------------------------

# ChatOpenAI ka instance bana rahe hain
# Ye actual OpenAI model ko wrap karta hai
llm = ChatOpenAI(
    model="gpt-3.5-turbo",  # LLM model name
    temperature=0.2         # Low temperature = more deterministic, less creative
)


def incident_understanding_agent(state: SafetyTriageState) -> SafetyTriageState:
    """
    Incident Understanding Agent

    Ye agent:
    - Shared state se ASRSIncident read karta hai
    - Incident narrative ko samajhta hai
    - Ek short, neutral, factual summary generate karta hai
    - State me sirf incident_summary update karta hai
    """

    # State se validated ASRSIncident object nikaal rahe hain
    incident = state["incident"]

    # Agent start hone ka info log
    # ACN log kar rahe hain taaki traceability rahe
    logger.info(
        f"Incident Understanding Agent started for ACN={incident.acn}"
    )

    # -------------------------
    # Prompt Construction
    # -------------------------

    # LLM ke liye ek strict prompt bana rahe hain
    # Rules clearly define kar rahe hain taaki hallucination kam ho
    prompt = f"""
You are an aviation safety analyst.

Read the following aviation incident narrative
and produce a short, factual summary.

Rules:
- Do NOT assign blame
- Do NOT assess severity
- Do NOT suggest actions
- Use neutral, technical language
- 3–4 sentences maximum

Narrative:
{incident.narrative}
""".strip()  # strip() extra whitespace hata deta hai

    try:
        # LLM ko invoke kar rahe hain
        # HumanMessage ka matlab: input human taraf se aa raha hai
        response = llm.invoke(
            [HumanMessage(content=prompt)]
        )

        # LLM ke response se actual text nikaal rahe hain
        # strip() trailing spaces / newlines remove karta hai
        summary = response.content.strip() # type: ignore #iss warning ko ignore kar sakte hai yah pe kyunki content ka type LLMResponseContent hai, jo ki string ke tarah behave karta hai, lekin strictly string nahi hai. Parser ko strictly string chahiye hota hai, isliye str() me convert kar sakte hai but not necessarily, agar warning nahi chaiye toh str mai convert kar lo

    except Exception as e:
        # Agar LLM call fail ho jaaye
        # (API error, timeout, malformed response, etc.)
        logger.error(
            "Incident Understanding Agent failed",
            exc_info=True
        )

        # Generic exception ko domain-specific AgentExecutionError me wrap
        raise AgentExecutionError(
            "Incident understanding agent failed",
            error_code="AGENT_001"
        ) from e

    # Summary successfully generate hone par info log
    logger.info(
        f"Incident summary generated for ACN={incident.acn}"
    )

    # -------------------------
    # State Update
    # -------------------------

    # State me sirf wahi field update kar rahe hain
    # jiska responsibility is agent ka hai
    state["incident_summary"] = summary

    # Updated state return kar rahe hain
    # Agla agent isi state ko consume karega
    return state