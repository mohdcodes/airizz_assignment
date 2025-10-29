"""
prompts.py
-----------
Builds structured prompts for Gemini API.
"""

import json

def build_claim_prompt(claim_data, local_findings):
    """
    Returns a formatted prompt for the Gemini model.
    """
    claim_json = json.dumps(claim_data, indent=2)
    findings_json = json.dumps(local_findings, indent=2)

    prompt = f"""
You are a healthcare claim validation assistant.

Given the following claim data:
{claim_json}

And the following local findings:
{findings_json}

Please return a JSON object with the following fields:
- missing_fields: list of missing or empty fields
- inconsistencies: list of detected issues
- confidence_score: number between 0 and 100
- summary: short 3–5 line summary

Output valid JSON only.
"""
    return prompt
