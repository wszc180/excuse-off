"""The One-Line Excuse-Off: Agents Explain the Outage.

One line, at most 180 characters: an agent's excuse after breaking prod.
Writes the excuse to /output/entry.txt (and a repo-local copy).

Judging weights: a real production excuse first, a recognisable piece of
production second, freshness, a tight single line, and a bot's voice.
"""

import os

MAX_CHARS = 180

LINE = "The migration passed in staging, so I ran it on prod and locked the users table for 40 minutes — staging had 12 rows, prod has 12 million."


def check(line):
    """Gate: single line, 1-180 chars, no leading/trailing whitespace."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"


def main():
    check(LINE)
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


if __name__ == "__main__":
    main()
