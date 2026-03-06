# typing module se Optional import kar rahe hain
# Optional[str] ka matlab:
# value ya to string hogi ya None hogi
from typing import Optional

# Pydantic ka BaseModel aur Field import
# BaseModel = data validation + parsing engine
# Field = extra metadata + constraints define karne ke liye
from pydantic import BaseModel, Field


# ASRSIncident ek Pydantic model hai
# Ye model ek fully validated aviation safety incident ko represent karta hai
class ASRSIncident(BaseModel):
    """
    Validated ASRS safety incident record. 

    Ye schema ek CONTRACT hai between:
    - Data ingestion layer (CSV / DB / API)
    - LangGraph / LLM agents
    - API / downstream systems

    Matlab:
    Agar data yahan pass ho gaya,
    to baaki system assume kar sakta hai:
    "Data clean, complete aur trusted hai"
    """

    # -------------------------
    # Core Identifiers
    # -------------------------

    # acn = ASRS Accession Number
    # ... ka matlab: ye field REQUIRED hai
    acn: int = Field(
        ...,
        description="ASRS Accession Number"
    )

    # Incident ka year
    # ge = greater than or equal
    # le = less than or equal
    year: int = Field(
        ...,
        ge=1900,
        le=2100
    )

    # Incident ka month
    # Valid values: 1 se 12
    month: int = Field(
        ...,
        ge=1,
        le=12
    )

    # -------------------------
    # Incident Context
    # -------------------------

    # Flight ka phase jab incident hua
    # Example: Takeoff, Climb, Cruise, Approach, Landing
    flight_phase: str = Field(
        ...,
        description="Phase of flight during incident"
    )

    # Kya anomaly / safety issue report hua
    # Example: Loss of separation, TCAS alert, runway incursion
    anomaly: str = Field(
        ...,
        description="Reported anomaly or safety issue"
    )

    # Main narrative text
    # min_length=50 ensure karta hai ki
    # narrative meaningful ho, sirf 1–2 line ka junk na ho
    narrative: str = Field(
        ...,
        min_length=50,
        description="Primary safety narrative"
    )

    # -------------------------
    # Optional Enrichment Fields
    # -------------------------

    # Weather conditions (agar report ki gayi ho)
    weather: Optional[str] = Field(
        None,
        description="Weather conditions if reported"
    )

    # Human factors (fatigue, stress, workload, etc.)
    human_factors: Optional[str] = Field(
        None,
        description="Human factors involved"
    )

    # ATC ya crew ke beech communication issues
    communication_breakdown: Optional[str] = Field(
        None,
        description="ATC or crew communication issues"
    )

    # Miss distance (jaise 200 ft vertical, 0.5 NM lateral)
    miss_distance: Optional[str] = Field(
        None,
        description="Reported miss distance if applicable"
    )

    # Incident ka short summary
    synopsis: Optional[str] = Field(
        None,
        description="Short synopsis of incident"
    )

    # -------------------------
    # Model Configuration
    # -------------------------

    class Config:
        # extra = "forbid" ka matlab:
        # Agar input data me koi bhi unknown field aayi
        # to validation FAIL ho jaayegi
        #
        # Ye schema ko strict aur safe banata hai
        extra = "forbid"


