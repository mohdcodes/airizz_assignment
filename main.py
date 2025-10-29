"""
main.py
--------
Main script for the AI Claims Validation Assistant using Gemini API.
"""

import json
import google.generativeai as genai
from prompts import build_claim_prompt
from utils import find_missing_fields, basic_checks, derive_local_inconsistencies
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")


def validate_claim(input_path, output_path):
    """
    Reads claim data, validates it locally, sends it to Gemini,
    and writes the structured output to a file.
    """
    # Load claim data
    with open(input_path, "r") as f:
        claim = json.load(f)

    # Perform local checks
    required_fields = [
        "patient_name", "patient_id", "diagnosis", "treatment_date",
        "claim_amount", "insurance_id", "doctor_name", "hospital_name"
    ]

    missing_fields = find_missing_fields(claim, required_fields)
    checks = basic_checks(claim)
    inconsistencies = derive_local_inconsistencies(claim)

    local_findings = {
        "missing_fields": missing_fields,
        "basic_checks": checks,
        "inconsistencies": inconsistencies
    }

    # Build the prompt
    prompt = build_claim_prompt(claim, local_findings)

    # Configure Gemini and initialize model
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Generate response
    response = model.generate_content(prompt)
    response_text = response.text.strip()

    # Clean up markdown code block if present
    if "```" in response_text:
        response_text = response_text.replace("```json", "").replace("```", "").strip()

    # Try to parse JSON
    try:
        parsed = json.loads(response_text)
    except json.JSONDecodeError:
        parsed = {
            "error": "Failed to parse Gemini response",
            "raw_output": response.text
        }

    # Write output to file
    with open(output_path, "w") as f:
        json.dump(parsed, f, indent=2)

    print("Validation complete. Output saved to", output_path)


if __name__ == "__main__":
    """
    Run the program using:
        python main.py
    """
    validate_claim("sample_input.json", "sample_output.json")
