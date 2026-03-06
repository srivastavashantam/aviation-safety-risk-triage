"""
ASRS High Risk Incident Miner

Purpose
-------
Identify potentially high-risk aviation incidents from the ASRS dataset
using heuristic keyword detection and proximity indicators.

Used for:
1. Dataset exploration
2. Feeding difficult cases into the agent pipeline
3. Pre-filtering incidents before running expensive LLM agents
"""

from typing import List, Dict
import pandas as pd
import re

def safe_int(value):
    """
    Safely convert pandas value to int.
    Handles numpy types, None, NaN etc.
    """

    if pd.isna(value):
        return None

    try:
        return int(value)
    except (ValueError, TypeError):
        return None


# ------------------------------------------------
# Risk keyword tiers
# ------------------------------------------------

CRITICAL_KEYWORDS = [
    "tcas",
    "resolution advisory",
    "tcas ra",
    "near midair",
    "near collision",
    "traffic collision",
    "loss of separation",
    "runway incursion",
    "engine failure",
    "engine fire",
    "stall warning",
    "stick shaker",
    "gpws",
    "terrain warning",
    "pull up",
    "mayday",
    "declared emergency",
]

CONFLICT_KEYWORDS = [
    "close traffic",
    "traffic alert",
    "conflict alert",
    "less than standard separation",
    "minimum separation",
    "proximity",
]

RUNWAY_KEYWORDS = [
    "entered runway",
    "wrong runway",
    "runway crossing",
    "hold short",
    "airspace violation",
]


# ------------------------------------------------
# Distance proximity patterns
# ------------------------------------------------

DISTANCE_PATTERNS = [
    r"\b\d{2,4}\s*ft\b",
    r"\b\d+\.?\d*\s*nm\b",
]


# ------------------------------------------------
# Minimum score threshold
# ------------------------------------------------

MIN_RISK_SCORE = 3


# ------------------------------------------------
# Risk scoring function
# ------------------------------------------------

def calculate_risk_score(narrative: str) -> float:
    """
    Compute heuristic aviation risk score.

    Parameters
    ----------
    narrative : str

    Returns
    -------
    float
        risk score
    """

    score = 0

    for kw in CRITICAL_KEYWORDS:
        if kw in narrative:
            score += 3

    for kw in CONFLICT_KEYWORDS:
        if kw in narrative:
            score += 2

    for kw in RUNWAY_KEYWORDS:
        if kw in narrative:
            score += 1.5

    for pattern in DISTANCE_PATTERNS:
        if re.search(pattern, narrative):
            score += 1

    return score


# ------------------------------------------------
# High risk record miner
# ------------------------------------------------

def find_high_risk_records(
    df: pd.DataFrame,
    limit: int = 10
) -> List[Dict]:
    """
    Scan ASRS dataframe and return high-risk incidents.

    Parameters
    ----------
    df : pd.DataFrame
        ASRS dataset

    limit : int
        max number of incidents to return

    Returns
    -------
    List[Dict]
    """

    results: List[Dict] = []

    narratives = df["Report 1.Narrative"].fillna("")

    for idx, narrative in narratives.items():

        narrative = narrative.lower().strip()

        if not narrative:
            continue

        score = calculate_risk_score(narrative)

        if score < MIN_RISK_SCORE:
            continue

        acn = safe_int(df.at[idx, "ACN"])

        results.append({
            "row_index": idx,
            "acn": acn,
            "risk_score": score
        })

    results.sort(
        key=lambda x: x["risk_score"],
        reverse=True
    )

    return results[:limit]