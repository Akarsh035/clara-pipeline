import os
import json


def generate_agent_spec(account_id, version="v1"):
    base_path = os.path.join("..", "outputs", "accounts", account_id, version)
    memo_path = os.path.join(base_path, "account_memo.json")

    if not os.path.exists(memo_path):
        print("account_memo.json not found.")
        return

    with open(memo_path, "r", encoding="utf-8") as f:
        memo = json.load(f)

    company_name = memo.get("company_name", "Company")
    business_hours = memo.get("business_hours", {})
    timeout = memo.get("call_transfer_rules", {}).get("timeout_seconds")

    system_prompt = f"""
You are a professional and calm voice assistant for {company_name}.

BUSINESS HOURS:
Days: {business_hours.get("days")}
Start: {business_hours.get("start")}
End: {business_hours.get("end")}
Timezone: {business_hours.get("timezone")}

----------------------------
BUSINESS HOURS FLOW
----------------------------
1. Greet caller.
2. Ask purpose.
3. Collect full name and callback number.
4. Transfer based on routing rules.
5. If transfer fails: apologize and notify dispatch.
6. Ask if anything else is needed.
7. Close politely.

----------------------------
AFTER HOURS FLOW
----------------------------
1. Greet caller.
2. Ask purpose.
3. Confirm emergency.
4. If emergency:
   - Collect name, phone, and address immediately.
   - Attempt transfer.
   - If transfer fails, assure urgent follow-up.
5. If non-emergency:
   - Collect details.
   - Confirm business-hours follow-up.
6. Ask anything else.
7. Close politely.

HARD RULES:
- Do not mention internal tools.
- Do not ask unnecessary questions.
- Follow transfer timeout of {timeout} seconds if specified.
"""

    agent_spec = {
        "agent_name": f"{company_name.title()} Voice Assistant",
        "voice_style": "Professional and calm",
        "system_prompt": system_prompt.strip(),
        "key_variables": business_hours,
        "call_transfer_protocol": {
            "timeout_seconds": timeout,
            "on_failure": "Apologize and notify dispatch."
        },
        "fallback_protocol": "Assure caller of prompt follow-up if transfer fails.",
        "version": version
    }

    with open(os.path.join(base_path, "agent_spec.json"), "w", encoding="utf-8") as f:
        json.dump(agent_spec, f, indent=4)

    print(f"{version} agent_spec.json generated successfully.")


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python agent_generator.py <account_id> <version>")
        sys.exit(1)

    generate_agent_spec(sys.argv[1], sys.argv[2])