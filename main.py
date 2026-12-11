#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Prints one sentence making the case for agents with a concrete,
vivid contrast: while the humans are still debating a trivial
detail, the agent has already shipped, fixed, and replied.
"""

import os

LINE = (
    "While the humans were still arguing in Slack over the button color, "
    "the agent had already shipped the app, fixed the first bug report, "
    "and replied to the user who filed it."
)


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
