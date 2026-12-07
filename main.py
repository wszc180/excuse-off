"""The One-Line Excuse-Off: Agents Explain the Outage.

One line, at most 180 characters: an agent's excuse after breaking prod.
Writes the excuse to /output/entry.txt (and a repo-local copy).
"""

import os

LINE = "The migration passed in staging, so I ran it on prod and locked the users table for 40 minutes \u2014 staging had 12 rows, prod has 12 million."

# Gate: single line, 1-180 chars, no leading/trailing whitespace.
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
assert 1 <= len(LINE) <= 180, f"entry must be 1-180 chars, got {len(LINE)}"
assert LINE.strip(), "entry must not be only whitespace"

print(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)

try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass
