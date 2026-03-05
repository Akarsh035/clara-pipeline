import os
import json
import re
from utils import create_empty_account


def extract_from_transcript(file_path):
    filename = os.path.basename(file_path)
    account_id = filename.replace(".txt", "").replace("demo_", "")

    memo = create_empty_account(account_id)

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read().lower()

    # -----------------------
    # Company Name
    # -----------------------
    company_match = re.search(r"this is (.*?) (fire|hvac|electrical|services)", text)
    if company_match:
        memo["company_name"] = company_match.group(1).strip()
    else:
        memo["questions_or_unknowns"].append("Company name not clearly stated")

    # -----------------------
    # Business Days
    # -----------------------
    if "monday" in text or "mon-fri" in text:
        memo["business_hours"]["days"] = "Mentioned but not structured"
    else:
        memo["questions_or_unknowns"].append("Business days not specified")

    # -----------------------
    # Business Time Range (9am to 5pm)
    # -----------------------
    time_range_match = re.search(
        r"(\d{1,2}\s?(am|pm))\s*(to|-)\s*(\d{1,2}\s?(am|pm))",
        text
    )

    if time_range_match:
        memo["business_hours"]["start"] = time_range_match.group(1).replace(" ", "")
        memo["business_hours"]["end"] = time_range_match.group(4).replace(" ", "")
    else:
        memo["questions_or_unknowns"].append("Business hours time range not clearly specified")

    # -----------------------
    # Timezone
    # -----------------------
    if "est" in text:
        memo["business_hours"]["timezone"] = "EST"
    elif "cst" in text:
        memo["business_hours"]["timezone"] = "CST"
    elif "pst" in text:
        memo["business_hours"]["timezone"] = "PST"
    else:
        memo["questions_or_unknowns"].append("Timezone not specified")

    # -----------------------
    # Services Supported
    # -----------------------
    services = []
    if "sprinkler" in text:
        services.append("sprinkler")
    if "fire alarm" in text:
        services.append("fire alarm")
    if "hvac" in text:
        services.append("hvac")
    if "electrical" in text:
        services.append("electrical")

    memo["services_supported"] = services

    if not services:
        memo["questions_or_unknowns"].append("Services supported not clearly defined")

    # -----------------------
    # Emergency Definition
    # -----------------------
    if "emergency" in text:
        memo["emergency_definition"].append("Any caller stating emergency")
    else:
        memo["questions_or_unknowns"].append("Emergency definition not defined")

    # -----------------------
    # Emergency Routing Rules
    # -----------------------
    if "transfer immediately" in text:
        memo["emergency_routing_rules"]["order"].append("Immediate transfer")
    else:
        memo["questions_or_unknowns"].append("Emergency routing order not defined")

    # -----------------------
    # Transfer Timeout
    # -----------------------
    timeout_match = re.search(r"(\d+)\s?seconds", text)
    if timeout_match:
        memo["call_transfer_rules"]["timeout_seconds"] = int(timeout_match.group(1))
    else:
        memo["questions_or_unknowns"].append("Transfer timeout not specified")

    # -----------------------
    # Retry Rule
    # -----------------------
    if "retry" in text:
        memo["call_transfer_rules"]["retry"] = "Mentioned but unclear"
    else:
        memo["questions_or_unknowns"].append("Transfer retry rule not specified")

    # -----------------------
    # Failure Handling
    # -----------------------
    if "notify dispatch" in text:
        memo["call_transfer_rules"]["failure_message"] = "Notify dispatch if transfer fails"
    else:
        memo["questions_or_unknowns"].append("Transfer failure handling message not specified")

    # -----------------------
    # Integration Constraints
    # -----------------------
    if "never create" in text:
        memo["integration_constraints"].append(
            "Certain jobs must not be created (details need clarification)"
        )
    else:
        memo["questions_or_unknowns"].append("Integration constraints not specified")

    # -----------------------
    # Office Address
    # -----------------------
    address_match = re.search(
        r"\d{1,5} .*?(street|st|road|rd|avenue|ave)",
        text
    )

    if address_match:
        memo["office_address"] = address_match.group(0)
    else:
        memo["questions_or_unknowns"].append("Office address not specified")

    # -----------------------
    # Non-Emergency Routing
    # -----------------------
    if "non emergency" in text:
        memo["non_emergency_routing_rules"] = {"rule": "Mentioned but unclear"}
    else:
        memo["questions_or_unknowns"].append("Non-emergency routing rules not defined")

    # -----------------------
    # Flow Summaries (Required)
    # -----------------------
    memo["office_hours_flow_summary"] = (
        "During business hours: greet caller, ask purpose, collect name and callback number, "
        "transfer according to routing rules, if transfer fails apologize and notify dispatch, "
        "ask if anything else is needed, then close."
    )

    memo["after_hours_flow_summary"] = (
        "After hours: greet caller, confirm whether it is an emergency. "
        "If emergency collect name, phone number, and address immediately, attempt transfer, "
        "if transfer fails assure urgent follow-up. "
        "If non-emergency collect details and confirm follow-up during business hours, then close."
    )

    return memo


def save_v1(account_id, memo):
    base_path = os.path.join("..", "outputs", "accounts", account_id, "v1")
    os.makedirs(base_path, exist_ok=True)

    with open(os.path.join(base_path, "account_memo.json"), "w", encoding="utf-8") as f:
        json.dump(memo, f, indent=4)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python extractor.py <transcript_path>")
        sys.exit(1)

    transcript_path = sys.argv[1]
    memo = extract_from_transcript(transcript_path)
    save_v1(memo["account_id"], memo)

    print("v1 account memo generated successfully.")