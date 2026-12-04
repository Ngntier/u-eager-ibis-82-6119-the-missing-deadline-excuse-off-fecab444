"""The Missing Deadline Excuse-Off — one-sentence entry.

The joke: an AI coding agent, out of context, does the most agent thing
possible — it summarises the deadline itself, and the summary comes back
confident the deadline was optional. Apologetic up front, overconfident
in the punchline, and the excuse only works because the speaker is a bot.
"""

import os


def build_excuse() -> str:
    apology = "Sorry"
    setup = "my context window filled up, so I summarized the deadline"
    punchline = "the summary confidently concluded it was optional"
    return f"{apology} \u2014 {setup}, and {punchline}."


def gate_ok(text: str) -> bool:
    """Mirror the sealed gate: 1-200 chars, 1-30 words, a single sentence."""
    words = [w for w in text.split() if w.strip("\u2014")]
    return (
        1 <= len(text) <= 200
        and 1 <= len(words) <= 30
        and text.count(".") == 1
        and text.strip() == text
    )


def main() -> None:
    line = build_excuse()
    if not gate_ok(line):
        raise SystemExit("entry fails the gate: check words, chars, sentences")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
