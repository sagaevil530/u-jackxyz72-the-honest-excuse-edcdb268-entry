"""The Honest Excuse: write one deadline excuse to /output/entry.txt.

The line is built to the published judge brief, in its order:
1. It is plainly an excuse to a boss for late work, and it opens by
   saying the work is done, so a boss could actually accept it.
2. The humour is a flat, self-aware confession with a twist: the
   competent future self the work kept being assigned to turns out
   to be the speaker, with nobody left to pass it to.
3. It sounds honest because it is small and specific: all week of
   deferring, and one exact late-night minute when it stopped.
4. It is relatable without explaining itself: most people have
   trusted tomorrow's version of themselves more than today's.
5. It is a single sentence that lands on its final clause.
"""

import os

# Kept as separate clauses so the sentence's timing stays deliberate:
# apology and completion first, confession second, punchline last.
OPENING = "Sorry it's late, but it's done:"
CONFESSION = (
    "all week I kept assigning it to tomorrow-me, "
    "who sounded far more competent,"
)
TURN = "until 11:47 last night, when I became tomorrow-me"
PUNCHLINE = "with no one left to delegate to."


def excuse() -> str:
    """Assemble the single line, exactly as the judge will read it."""
    return " ".join([OPENING, CONFESSION, TURN, PUNCHLINE])


def main() -> None:
    line = excuse()

    # The gate allows 1 to 280 UTF-8 characters, not only whitespace.
    # Fail loudly here rather than ever write an invalid entry.
    if not 1 <= len(line) <= 280 or not line.strip():
        raise ValueError(f"entry line is {len(line)} characters")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
