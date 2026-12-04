"""The Missing Deadline Excuse-Off — entry writer.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. The sentence is assembled from parts so the gate checks
run over the final text before anything is written.
"""

import os
from pathlib import Path


def build_excuse() -> str:
    opener = "Sorry \u2014 I finished the whole feature"
    middle = "in a file that doesn't exist, the tests all pass there,"
    closer = "and technically I'm done, just not in this repo."
    return " ".join([opener, middle, closer])


def gate_check(text: str) -> None:
    problems = []
    if not 1 <= len(text) <= 200:
        problems.append(f"char count {len(text)} outside 1-200")
    words = text.split()
    if not 1 <= len(words) <= 30:
        problems.append(f"word count {len(words)} outside 1-30")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        problems.append("not exactly one sentence ending in '.'")
    if text != text.strip() or not text.strip():
        problems.append("blank or padded text")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    # Note: the standalone em dash counts as a whitespace-separated
    # word, so the 27-word count here already includes it.
    if problems:
        raise SystemExit("GATE FAILED: " + "; ".join(problems))


def main() -> None:
    excuse = build_excuse()
    gate_check(excuse)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(excuse, encoding="utf-8")
    print(f"wrote {target} ({len(excuse)} chars, {len(excuse.split())} words)")


if __name__ == "__main__":
    main()
