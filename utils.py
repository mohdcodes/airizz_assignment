"""
utils.py
---------
Contains helper functions for local claim validation checks.
"""

from dateutil import parser
import datetime

def find_missing_fields(claim, required_fields):
    """
    Identifies missing or empty fields in the claim data.
    """
    missing = []
    for field in required_fields:
        value = claim.get(field)
        if value is None or (isinstance(value, str) and value.strip() == ""):
            missing.append(field)
    return missing


def basic_checks(claim):
    """
    Performs simple logical checks on claim data.
    Returns a dictionary with boolean flags.
    """
    checks = {}
    # Check if claim_amount is positive
    checks["claim_amount_positive"] = claim.get("claim_amount", 0) > 0

    # Check if treatment_date is not in the future
    tdate = claim.get("treatment_date")
    if tdate:
        try:
            parsed_date = parser.parse(tdate)
            checks["treatment_date_not_future"] = parsed_date <= datetime.datetime.now()
        except Exception:
            checks["treatment_date_not_future"] = False
    else:
        checks["treatment_date_not_future"] = False

    return checks


def derive_local_inconsistencies(claim):
    """
    Finds basic inconsistencies (like future treatment dates).
    """
    issues = []
    tdate = claim.get("treatment_date")
    if tdate:
        try:
            parsed_date = parser.parse(tdate)
            if parsed_date > datetime.datetime.now():
                issues.append({
                    "field": "treatment_date",
                    "issue": "Treatment date is in the future.",
                    "value": tdate
                })
        except Exception:
            issues.append({
                "field": "treatment_date",
                "issue": "Invalid date format.",
                "value": tdate
            })
    return issues
