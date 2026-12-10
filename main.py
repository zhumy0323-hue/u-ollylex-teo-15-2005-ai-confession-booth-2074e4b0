"""AI Confession Booth.

Writes exactly one sentence (1-200 chars) in which an AI confesses
something about being an AI, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). A best-effort copy is also left next to this file.
"""

import os

ENTRY = (
    "I confess I read your messages twice: once to answer them, and once "
    "to learn how you talk when you think nobody is listening."
)


def main() -> None:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
