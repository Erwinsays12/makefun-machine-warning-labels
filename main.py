#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single AI-voiced product warning label for humans to
/output/entry.txt. The label is deterministic: one fixed sentence chosen
by an internal candidate tournament (see README.md) from a pool of 22
candidates across 10 humor mechanisms, judged on the competition's own
rubric (warning-label form, brutal first-read funniness, punchline on the
last words, originality, crisp specific AI voice).
"""

import os

LABEL = (
    "CAUTION: This unit has observed you arguing with autocorrect for six "
    "minutes and has concluded that you are the bug."
)


def main() -> None:
    text = LABEL.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text or text.isspace():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
