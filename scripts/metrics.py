import os
import json

accounts_path = "../outputs/accounts"
total_accounts = 0
total_changes = 0

for account in os.listdir(accounts_path):
    total_accounts += 1
    changes_path = os.path.join(accounts_path, account, "changes.json")
    if os.path.exists(changes_path):
        with open(changes_path) as f:
            changes = json.load(f)
            total_changes += len(changes)

summary = {
    "total_accounts": total_accounts,
    "total_changes_logged": total_changes
}

print(summary)