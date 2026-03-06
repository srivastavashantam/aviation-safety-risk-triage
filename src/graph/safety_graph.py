# # src/graph/safety_graph.py

# from langgraph.graph import StateGraph, END

# from src.state.safety_state import SafetyTriageState

# # REAL agent import
# from src.agents.incident_understanding import incident_understanding_agent


# # -------------------------
# # Placeholder nodes (future agents)
# # -------------------------

# def severity_assessment_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# def human_factors_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# def escalation_decision_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# # -------------------------
# # Graph Builder
# # -------------------------

# def build_safety_triage_graph():
#     """
#     Build and compile the LangGraph for Aviation Safety Risk Triage.
#     """

#     graph = StateGraph(SafetyTriageState)

#     # Register nodes
#     graph.add_node(
#         "incident_understanding",
#         incident_understanding_agent   # REAL AGENT
#     )

#     graph.add_node("severity_assessment", severity_assessment_node)
#     graph.add_node("human_factors_analysis", human_factors_node)
#     graph.add_node("escalation_decision", escalation_decision_node)

#     # Define flow
#     graph.set_entry_point("incident_understanding")

#     graph.add_edge("incident_understanding", "severity_assessment")
#     graph.add_edge("severity_assessment", "human_factors_analysis")
#     graph.add_edge("human_factors_analysis", "escalation_decision")
#     graph.add_edge("escalation_decision", END)

#     return graph.compile()


#-------------------------------------------------------------After 2nd Agent#----------------------------------------------------------#

# src/graph/safety_graph.py

# from langgraph.graph import StateGraph, END

# from src.state.safety_state import SafetyTriageState

# # REAL agents
# from src.agents.incident_understanding import incident_understanding_agent
# from src.agents.severity_assessment import severity_assessment_agent


# # -------------------------
# # Placeholder nodes (future agents)
# # -------------------------

# def human_factors_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# def escalation_decision_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# # -------------------------
# # Graph Builder
# # -------------------------

# def build_safety_triage_graph():
#     """
#     Build and compile the LangGraph for Aviation Safety Risk Triage.
#     """

#     graph = StateGraph(SafetyTriageState)

#     # Register REAL nodes
#     graph.add_node("incident_understanding", incident_understanding_agent)
#     graph.add_node("severity_assessment", severity_assessment_agent)

#     # Future nodes (still placeholders)
#     graph.add_node("human_factors_analysis", human_factors_node)
#     graph.add_node("escalation_decision", escalation_decision_node)

#     # Flow
#     graph.set_entry_point("incident_understanding")

#     graph.add_edge("incident_understanding", "severity_assessment")
#     graph.add_edge("severity_assessment", "human_factors_analysis")
#     graph.add_edge("human_factors_analysis", "escalation_decision")
#     graph.add_edge("escalation_decision", END)

#     return graph.compile()



#----------------------------------------------after 3rd Agent#------------------------------------------------------------#

# src/graph/safety_graph.py

# from langgraph.graph import StateGraph, END

# from src.state.safety_state import SafetyTriageState

# # REAL agents
# from src.agents.incident_understanding import incident_understanding_agent
# from src.agents.severity_assessment import severity_assessment_agent
# from src.agents.human_factors_analysis import human_factors_agent


# # -------------------------
# # Placeholder (future)
# # -------------------------

# def escalation_decision_node(state: SafetyTriageState) -> SafetyTriageState:
#     return state


# # -------------------------
# # Graph Builder
# # -------------------------

# def build_safety_triage_graph():
#     """
#     Build and compile the LangGraph for Aviation Safety Risk Triage.
#     """

#     graph = StateGraph(SafetyTriageState)

#     # Register REAL nodes
#     graph.add_node("incident_understanding", incident_understanding_agent)
#     graph.add_node("severity_assessment", severity_assessment_agent)
#     graph.add_node("human_factors_analysis", human_factors_agent)

#     # Future node
#     graph.add_node("escalation_decision", escalation_decision_node)

#     # Flow
#     graph.set_entry_point("incident_understanding")

#     graph.add_edge("incident_understanding", "severity_assessment")
#     graph.add_edge("severity_assessment", "human_factors_analysis")
#     graph.add_edge("human_factors_analysis", "escalation_decision")
#     graph.add_edge("escalation_decision", END)

#     return graph.compile()


#-----------------------------------------------after 4th Agent#------------------------------------------------------------#

# # src/graph/safety_graph.py

# from langgraph.graph import StateGraph, END

# from src.state.safety_state import SafetyTriageState

# # REAL agents
# from src.agents.incident_understanding import incident_understanding_agent
# from src.agents.severity_assessment import severity_assessment_agent
# from src.agents.human_factors_analysis import human_factors_agent
# from src.agents.escalation_decision import escalation_decision_agent


# def build_safety_triage_graph():
#     """
#     Build and compile the LangGraph for Aviation Safety Risk Triage.
#     """

#     graph = StateGraph(SafetyTriageState)

#     # Register nodes
#     graph.add_node("incident_understanding", incident_understanding_agent)
#     graph.add_node("severity_assessment", severity_assessment_agent)
#     graph.add_node("human_factors_analysis", human_factors_agent)
#     graph.add_node("escalation_decision", escalation_decision_agent)

#     # Define flow
#     graph.set_entry_point("incident_understanding")

#     graph.add_edge("incident_understanding", "severity_assessment")
#     graph.add_edge("severity_assessment", "human_factors_analysis")
#     graph.add_edge("human_factors_analysis", "escalation_decision")
#     graph.add_edge("escalation_decision", END)

#     return graph.compile()




#----------------------------------------------#--------------------------------------------#_--------------------------------------

#---------------------------AFTER HUMAN IN THE LOOP GATE and Analyst Review#--------------------------------------------#--------------------------------------------#

# src/graph/safety_graph.py

from langgraph import graph
from langgraph.graph import StateGraph, END

from src.agents.human_review_gate import human_review_gate_agent
from src.state.safety_state import SafetyTriageState

# REAL agents
from src.agents.incident_understanding import incident_understanding_agent
from src.agents.severity_assessment import severity_assessment_agent
from src.agents.human_factors_analysis import human_factors_agent
from src.agents.escalation_decision import escalation_decision_agent
from src.agents.analyst_review_agent import analyst_review_agent


def build_safety_triage_graph():
    """
    Build and compile the LangGraph for Aviation Safety Risk Triage.
    """

    graph = StateGraph(SafetyTriageState)

    # Register nodes
    graph.add_node("incident_understanding", incident_understanding_agent)
    graph.add_node("severity_assessment", severity_assessment_agent)
    graph.add_node("human_factors_analysis", human_factors_agent)
    graph.add_node("escalation_decision", escalation_decision_agent)
    graph.add_node("human_review_gate", human_review_gate_agent)
    graph.add_node("analyst_review", analyst_review_agent)    


    # Define flow
    graph.set_entry_point("incident_understanding")

    graph.add_edge("incident_understanding", "severity_assessment")        
    graph.add_edge("severity_assessment", "human_factors_analysis")
    graph.add_edge("human_factors_analysis", "escalation_decision")
    graph.add_edge("escalation_decision", "human_review_gate")
    graph.add_edge("human_review_gate", "analyst_review")
    graph.add_edge("analyst_review", END)
    return graph.compile()