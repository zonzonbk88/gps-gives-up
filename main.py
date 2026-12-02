"""Entry for make.fun "Where the GPS Finally Gives Up".

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt.
"""

import os

LINE = "In 200 feet, turn left. Then turn right. Then turn around. Then \u2014 you know what, no."


def main() -> None:
    # Enforce the bounty gate ourselves: 1-200 chars, one line, not blank.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
