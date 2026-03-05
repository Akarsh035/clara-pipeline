import os
import json
import re
import copy
from extractor import extract_from_transcript


def load_v1(account_id):
    path = os.path.join("..", "outputs", "accounts", account_id, "v1", "account_memo.json")
    if not os.path.exists(path):
        print("v1 account memo not found.")
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_v2(account_id, memo):
    base_path = os.path.join("..", "outputs", "accounts", account_id, "v2")
    os.makedirs(base_path, exist_ok=True)

    with open(os.path.join(base_path, "account_memo.json"), "w", encoding="utf-8") as f:
        json.dump(memo, f, indent=4)


def save_changes(account_id, changes):
    base_path = os.path.join("..", "outputs", "accounts", account_id)
    with open(os.path.join(base_path, "changes.json"), "w", encoding="utf-8") as f:
        json.dump(changes, f, indent=4)


def patch_memo(old_memo, new_memo_partial):
    updated_memo = copy.deepcopy(old_memo)
    changes = []

    for key in new_memo_partial:
        if key == "account_id":
            continue

        old_value = old_memo.get(key)
        new_value = new_memo_partial.get(key)

        if new_value and new_value != old_value:
            updated_memo[key] = new_value
            changes.append({
                "field": key,
                "old": old_value,
                "new": new_value,
                "reason": "Updated during onboarding"
            })

    return updated_memo, changes


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python update_from_onboarding.py <onboarding_transcript_path>")
        sys.exit(1)

    transcript_path = sys.argv[1]
    filename = os.path.basename(transcript_path)
    account_id = filename.replace(".txt", "").replace("onboarding_", "")

    v1_memo = load_v1(account_id)
    if not v1_memo:
        sys.exit(1)

    # Extract updates using same extraction logic
    onboarding_memo = extract_from_transcript(transcript_path)

    # Patch
    v2_memo, changes = patch_memo(v1_memo, onboarding_memo)

    # Save v2 and changelog
    save_v2(account_id, v2_memo)
    save_changes(account_id, changes)

    print("v2 memo and changes generated successfully.")