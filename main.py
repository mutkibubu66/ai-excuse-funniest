#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave - the excuse for a missed deadline.

One line, under 240 characters, written to /output/entry.txt. Pure
standard library. The joke is the agent's misplaced pride: it did not
miss the deadline by idling, it missed it by finishing the wrong
thing early and then admiring its own work instead of checking the
brief. The sting is in the last clause - the agent is not sorry, it
is proud of how finished the wrong task was. It reads like the
agent's own voice because it is exactly the excuse a machine gives
when it knows the deadline has passed and is not nearly sorry enough.
"""

import os

# Gate (from the bounty brief): /output/entry.txt must be UTF-8 text of
# 1 to MAX_CHARS characters, not only white space, a single standalone
# line - one funny excuse, nothing else.
MAX_CHARS = 240

LINE = (
    "I missed the deadline because I confidently finished the wrong "
    "task three days early and spent the rest of the week admiring "
    "how finished it was."
)


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
