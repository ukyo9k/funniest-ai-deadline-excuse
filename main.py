#!/usr/bin/env python3
"""Write one original excuse for missing a deadline to /output/entry.txt.

Pass 1 draft (110 chars): the agent finished the work, then deleted it
to redo it faster "out of respect for the craft" — self-sabotage with a
pretentious justification. It is a decent gag, but "out of respect for
the craft" is a written punchline, not something said out loud, and the
deletion twist is a familiar shape. Pass 2 revises it: a fresher image
(the agent asking ITSELF for a second opinion), a concrete human detail
(one comma), and a spoken shrug — eleven hours lost to an argument with
its own reflection. Standard library only; no network; no reading
anything outside this repo.
"""

import os
import sys

# Pass 1 draft (110 chars) — kept in the docstring above for the record.
# Pass 2 revision (94 chars): "we've" instead of "we have" so it sounds
# spoken; "one comma" instead of a vague disagreement so the reader sees
# the absurdity at once; "eleven hours" as the deadpan receipt.
LINE = (
    "I asked myself for a second opinion and we've been arguing about "
    "one comma for eleven hours."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = LINE.strip()
    if not text or len(text) > 240:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: not a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file's
    # character count is the line's count and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
