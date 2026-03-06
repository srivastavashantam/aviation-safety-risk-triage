import sys
from pathlib import Path

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

import streamlit as st
import pandas as pd

from src.data.loader import load_asrs_csv, extract_record, build_asrs_incident
from src.graph.safety_graph import build_safety_triage_graph
from src.state.safety_state import SafetyTriageState

from src.evaluation.safety_dashboard import load_audit_data


st.set_page_config(
    page_title="Aviation Safety Triage System",
    page_icon="✈️",
    layout="wide"
)


st.title("✈️ Aviation Safety Risk Triage Dashboard")

st.markdown(
"""
AI-powered incident analysis system.

Pipeline:
Incident Understanding → Severity → Human Factors → Escalation → Human Review
"""
)

# -----------------------------
# Sidebar controls
# -----------------------------

st.sidebar.header("Controls")

dataset_path = st.sidebar.text_input(
    "ASRS CSV Path",
    "data/asrs.csv"
)

record_index = st.sidebar.number_input(
    "Incident Index",
    min_value=0,
    value=20
)

run_button = st.sidebar.button("Run Pipeline")

# -----------------------------
# Main layout
# -----------------------------

col1, col2 = st.columns([2, 1])


# -----------------------------
# Incident processing
# -----------------------------

if run_button:

    with st.spinner("Running safety triage pipeline..."):

        df = load_asrs_csv(dataset_path)

        record = extract_record(df, record_index)

        incident = build_asrs_incident(record)

        state: SafetyTriageState = {
            "incident": incident,
            "trace_id": f"run-{incident.acn}"
        }

        graph = build_safety_triage_graph()

        final_state = graph.invoke(state)

    st.success("Pipeline completed")

    with col1:

        st.subheader("Incident Summary")

        st.write(final_state.get("incident_summary"))

        st.subheader("Severity Assessment")

        st.metric(
            "Severity Level",
            final_state.get("severity")
        )

        st.write(final_state.get("severity_reason"))

        st.subheader("Human Factors")

        st.write(final_state.get("human_factors"))

        st.write(final_state.get("human_factors_reason"))

    with col2:

        st.subheader("Escalation Decision")

        st.metric(
            "Decision",
            final_state.get("escalation_decision")
        )

        st.write(final_state.get("escalation_reason"))

        st.subheader("Human Review")

        st.write(
            "Required:",
            final_state.get("human_review_required")
        )

        st.write(
            final_state.get("human_review_notes")
        )

        st.subheader("Analyst Decision")

        st.write(
            final_state.get("analyst_decision")
        )

        st.write(
            final_state.get("analyst_notes")
        )


# -----------------------------
# Audit analytics
# -----------------------------

st.divider()

st.header("System Analytics")

audit_df = load_audit_data()

if audit_df is not None:

    col1, col2, col3 = st.columns(3)

    with col1:

        st.subheader("Severity Distribution")

        severity_counts = audit_df["severity"].value_counts()

        st.bar_chart(severity_counts)

    with col2:

        st.subheader("Escalation Decisions")

        escalation_counts = audit_df["escalation_decision"].value_counts()

        st.bar_chart(escalation_counts)

    with col3:

        st.subheader("Analyst Decisions")

        analyst_counts = audit_df["analyst_decision"].value_counts()

        st.bar_chart(analyst_counts)


# -----------------------------
# Incident explorer
# -----------------------------

st.divider()

st.header("Incident Explorer")

if audit_df is not None:

    st.dataframe(
        audit_df[
            [
                "acn",
                "severity",
                "escalation_decision",
                "human_factors",
                "analyst_decision"
            ]
        ]
    )


# -----------------------------
# Manual Incident Analysis
# -----------------------------

import uuid

st.divider()

st.header("Manual Incident Analysis")

manual_narrative = st.text_area(
    "Enter Incident Narrative",
    height=200,
    placeholder="Example: Aircraft experienced TCAS RA during climb due to opposite direction traffic..."
)

run_manual = st.button("Analyze Manual Incident")


if run_manual and manual_narrative.strip():

    st.info("Running AI safety analysis...")

    graph = build_safety_triage_graph()

    # Generate synthetic ACN
    manual_acn = f"manual-{str(uuid.uuid4())[:8]}"

    # Minimal ASRS-like record
    manual_record = {

        "ACN": manual_acn,
        "Report 1.Narrative": manual_narrative,
        "Report 2.Narrative": manual_narrative
    }

    try:

        incident = build_asrs_incident(manual_record)

        state: SafetyTriageState = {

            "incident": incident,
            "trace_id": f"manual-{manual_acn}"
        }

        final_state = graph.invoke(state)

        st.success("Analysis completed")

        col1, col2 = st.columns([2,1])

        with col1:

            st.subheader("Incident Summary")

            st.write(final_state.get("incident_summary"))

            st.subheader("Severity")

            st.metric(
                "Severity Level",
                final_state.get("severity")
            )

            st.write(final_state.get("severity_reason"))

            st.subheader("Human Factors")

            st.write(final_state.get("human_factors"))

            st.write(final_state.get("human_factors_reason"))

        with col2:

            st.subheader("Escalation Decision")

            st.metric(
                "Decision",
                final_state.get("escalation_decision")
            )

            st.write(final_state.get("escalation_reason"))

            st.subheader("Human Review")

            st.write(
                "Required:",
                final_state.get("human_review_required")
            )

            st.write(
                final_state.get("human_review_notes")
            )

            st.subheader("Analyst Decision")

            st.write(
                final_state.get("analyst_decision")
            )

            st.write(
                final_state.get("analyst_notes")
            )

    except Exception as e:

        st.error(f"Manual incident analysis failed: {e}")


#-------------------1️⃣ Batch Incident Processing UI---------------------------_#

from typing import Dict, Any, cast

st.divider()

st.header("Batch Incident Processing")

uploaded_file = st.file_uploader(
    "Upload ASRS CSV",
    type=["csv"]
)

batch_size = st.number_input(
    "Number of incidents to process",
    min_value=1,
    max_value=500,
    value=10
)

run_batch = st.button("Run Batch Analysis")


if run_batch and uploaded_file is not None:

    st.info("Processing incidents...")

    df = pd.read_csv(uploaded_file, low_memory=False)

    graph = build_safety_triage_graph()

    results = []

    progress_bar = st.progress(0)

    for i in range(min(batch_size, len(df))):

        record = cast(Dict[str, Any], df.iloc[i].to_dict())

        try:
            
            incident = build_asrs_incident(record)

            state: SafetyTriageState = {
                "incident": incident,
                "trace_id": f"batch-{incident.acn}"
            }

            final_state = graph.invoke(state)

            results.append({

                "ACN": incident.acn,

                "Severity": final_state.get("severity"),

                "Escalation": final_state.get("escalation_decision"),

                "Human Factors": final_state.get("human_factors"),

                "Analyst Decision": final_state.get("analyst_decision")

            })

        except Exception as e:

            results.append({

                "ACN": "ERROR",

                "Severity": "ERROR",

                "Escalation": str(e)

            })

        progress_bar.progress((i + 1) / batch_size)

    results_df = pd.DataFrame(results)

    st.success("Batch processing completed")

    st.subheader("Batch Results")

    st.dataframe(results_df)

    st.download_button(
        "Download Results",
        results_df.to_csv(index=False),
        "batch_results.csv"
    )