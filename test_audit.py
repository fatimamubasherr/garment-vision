"""Regression checks for the published batch. Pass the original ZIP path."""
from collections import Counter
from pathlib import Path
import sys
from audit import audit

records = audit(Path(__file__).with_name("predictions.csv"), sys.argv[1])
assert len(records) == 157
assert all(r["labels"] for r in records.values())
assert sum(len(r["predictions"]) for r in records.values()) == 154
outcomes = Counter()
for r in records.values():
    predicted = {label for label, _ in r["predictions"]}
    assert r["status"] == ("REVIEW REQUIRED" if predicted else "PASS")
    if not predicted:
        outcomes["miss"] += 1
    elif predicted.intersection(r["labels"]):
        outcomes["overlap"] += 1
    else:
        outcomes["other"] += 1
assert outcomes == {"miss": 49, "overlap": 85, "other": 23}
assert sum("ThreadError" in r["labels"] and not r["predictions"] for r in records.values()) == 32
print("Verified image counts, detection totals, status, class overlap and missed thread errors.")
