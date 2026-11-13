# llm_extraction.py
# Your OpenAI symptom-extraction step + a wrapper that turns the result into a zone.
#
# Needs next to it:  system_prompt.py (FINAL_PROMPT)  and  triage_rules.py (evaluate_triage_level)
# Needs installed:   pip install openai
# Needs set:         OPENAI_API_KEY environment variable

import json
import os
import re

import streamlit as st
from openai import OpenAI

from system_prompt import FINAL_PROMPT
from triage_rules import (
    PRIMARY_TRIAGE_RULES,
    evaluate_triage_level
)

_client = None


def _get_client() -> OpenAI:
    global _client

    if _client is None:
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is missing")

        _client = OpenAI(
            api_key=api_key,
            timeout=20.0,
            max_retries=1
        )

    return _client


def get_llm_extraction(patient_text: str) -> list:
    """
    Sends the patient's text to the LLM Cloud API and returns the extracted symptoms.
    Returns [] if the call fails.
    """
    try:
        response = _get_client().chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},  # Forces strict JSON output
            messages=[
                {"role": "system", "content": FINAL_PROMPT},
                {"role": "user", "content": patient_text},
            ],
            temperature=0.0,  # Deterministic extraction
        )

        result = json.loads(response.choices[0].message.content)

        symptoms = result.get("extracted_symptoms")

        # Build the set of labels defined in the triage rules
        allowed_labels = {
            criterion
            for category in PRIMARY_TRIAGE_RULES.values()
            for criterion in category["clinical_criteria"]
        }

        # Check that the output is a list
        if not isinstance(symptoms, list):
            raise ValueError("Invalid symptom list")

        # Reject any label outside the predefined criteria
        if any(
            not isinstance(s, str) or s not in allowed_labels
            for s in symptoms
        ):
            raise ValueError("Unrecognized symptom label")

        # Remove duplicate labels
        return list(dict.fromkeys(symptoms))
    
    except Exception:
        st.error(
            "Symptom extraction is unavailable or produced "
            "an invalid response. Clinical staff review is required."
        )
        return []


def classify(patient_text: str):
    # Step 1: Extract symptoms using the LLM
    symptoms = get_llm_extraction(patient_text)

    # Step 2: Stop if nothing valid was extracted
    if not symptoms:
        return None, []

    # Step 3: Evaluate symptoms using Python rules
    triage_result = evaluate_triage_level(symptoms)

    # Step 4: Convert result to UI zone naming
    zone_mapping = {
        "RED": "red",
        "YELLOW": "amber",
        "GREEN": "green"
    }

    zone = zone_mapping.get(triage_result)

    return zone, symptoms