#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The whole entry is one line: the reply a cat leaves on its human's
inbox while the human is away on vacation. The joke is the cat's
terms of engagement -- a belly rub's worth of tolerance, measured in
seconds, followed by consequences. It sounds like a cat rather than
an office worker because the policy being announced is a feline one:
brief cooperation, then retaliation.
"""

import os

LINE = (
    "Auto-reply: my human is on vacation, so I'll treat your email "
    "like a belly rub \u2014 three seconds of tolerance, then consequences."
)


def main() -> None:
    # Fail loudly rather than write an entry the gate would reject:
    # one line, 1 to 200 characters, not only white space.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"line breaks the gate: {len(LINE)} characters")
    # A permissive umask keeps the output readable by the grader,
    # which reads it as a different user than the one running us.
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
