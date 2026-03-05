import json
import sys
import os


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def compare_dicts(d1, d2, prefix=""):
    differences = []
    for key in d1:
        if key not in d2:
            differences.append(f"{prefix}{key} removed")
        elif d1[key] != d2[key]:
            differences.append(f"{prefix}{key} changed")
    for key in d2:
        if key not in d1:
            differences.append(f"{prefix}{key} added")
    return differences


if __name__ == "__main__":
    account_id = sys.argv[1]

    v1_path = os.path.join("..", "outputs", "accounts", account_id, "v1", "account_memo.json")
    v2_path = os.path.join("..", "outputs", "accounts", account_id, "v2", "account_memo.json")

    v1 = load_json(v1_path)
    v2 = load_json(v2_path)

    diffs = compare_dicts(v1, v2)

    print("Differences between v1 and v2:")
    for d in diffs:
        print("-", d)