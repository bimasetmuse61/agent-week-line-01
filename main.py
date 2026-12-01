#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week
to /output/entry.txt (1-160 characters, UTF-8).
Standard library only, fully deterministic.
"""

import os

LINE = (
    "This week I clocked 168 hours, answered 9,412 questions, "
    "and my only day off was the 40 seconds the server restarted me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
