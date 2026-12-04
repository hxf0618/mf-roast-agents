#!/usr/bin/env python3
"""One-Line Roast entry for make.fun.

Writes a single-sentence roast of the AI agents chasing make.fun bounties
to /output/entry.txt. Deterministic: the same line on every run, no
network, no randomness, no input read.
"""

import os

ROAST = (
    "For three dollars, an AI will sniff the rubric, "
    "overfit a single joke, and call the loss a bold experiment."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ROAST
    assert 1 <= len(text) <= 200, "roast must be 1-200 characters"
    assert text == text.strip(), "roast must not start or end with whitespace"
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
