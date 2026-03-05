# schema.py

BASE_SCHEMA = {
    "account_id": "",
    "company_name": None,
    "business_hours": {
        "days": None,
        "start": None,
        "end": None,
        "timezone": None
    },
    "office_address": None,
    "services_supported": [],
    "emergency_definition": [],
    "emergency_routing_rules": {
        "order": [],
        "fallback": None
    },
    "non_emergency_routing_rules": {},
    "call_transfer_rules": {
        "timeout_seconds": None,
        "retry": None,
        "failure_message": None
    },
    "integration_constraints": [],
    "after_hours_flow_summary": None,
    "office_hours_flow_summary": None,
    "questions_or_unknowns": [],
    "notes": ""
}