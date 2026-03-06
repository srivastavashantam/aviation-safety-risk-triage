import pandas as pd
from pathlib import Path


AUDIT_LOG_FILE = Path("audit_logs/safety_decisions.jsonl")


def load_audit_data():

    if not AUDIT_LOG_FILE.exists():
        print("No audit logs found.")
        return None

    df = pd.read_json(AUDIT_LOG_FILE, lines=True)

    return df


# -------------------------
# System metrics
# -------------------------

def severity_distribution(df):

    print("\nSEVERITY DISTRIBUTION")

    counts = df["severity"].value_counts()

    print(counts)


def escalation_distribution(df):

    print("\nESCALATION DECISIONS")

    counts = df["escalation_decision"].value_counts()

    print(counts)


def human_factor_distribution(df):

    print("\nHUMAN FACTOR DISTRIBUTION")

    exploded = df["human_factors"].explode()

    print(exploded.value_counts())


# -------------------------
# AI performance metrics
# -------------------------

def escalation_effectiveness(df):

    print("\nESCALATION EFFECTIVENESS")

    high_cases = df[df["severity"] == "HIGH"]

    escalated = high_cases[
        high_cases["escalation_decision"] == "IMMEDIATE_ESCALATION"
    ]

    if len(high_cases) == 0:
        print("No high severity incidents")
        return

    rate = (len(escalated) / len(high_cases)) * 100

    print("High severity incidents:", len(high_cases))
    print("Escalated:", len(escalated))
    print(f"Coverage: {rate:.2f}%")


def analyst_override_rate(df):

    print("\nANALYST OVERRIDE RATE")

    escalation_cases = df[
        df["escalation_decision"] == "IMMEDIATE_ESCALATION"
    ]

    overrides = escalation_cases[
        escalation_cases["analyst_decision"] == "REJECT_ESCALATION"
    ]

    if len(escalation_cases) == 0:
        print("No escalation cases yet.")
        return

    rate = (len(overrides) / len(escalation_cases)) * 100

    print("Escalation cases:", len(escalation_cases))
    print("Overrides:", len(overrides))
    print(f"Override rate: {rate:.2f}%")


# -------------------------
# Incident explorer
# -------------------------

def incident_table(df):

    print("\nINCIDENT EXPLORER")

    table = df[[
        "acn",
        "severity",
        "escalation_decision",
        "human_factors",
        "analyst_decision"
    ]]

    print(table.head(10))


def top_high_risk(df):

    print("\nTOP HIGH RISK INCIDENTS")

    high = df[df["severity"] == "HIGH"]

    print(
        high[[
            "acn",
            "severity",
            "escalation_decision"
        ]].head(10)
    )


# -------------------------
# Main dashboard
# -------------------------

def run_dashboard():

    print("\n======================================")
    print("AVIATION SAFETY TRIAGE DASHBOARD")
    print("======================================")

    df = load_audit_data()

    if df is None:
        return

    severity_distribution(df)

    escalation_distribution(df)

    human_factor_distribution(df)

    escalation_effectiveness(df)

    analyst_override_rate(df)

    incident_table(df)

    top_high_risk(df)

    print("\n======================================")
    print("Dashboard complete")
    print("======================================\n")


if __name__ == "__main__":
    run_dashboard()