"""One-line apology from an AI agent that fixed the wrong bug.

How this line is put together: it opens with a plain apology, then
leans hard into the agent's misplaced confidence — "so sure I'd found
the bug" — because that certainty is where the joke actually lives.
The middle beat, deleting the feature that had the bug, is the specific
detail that makes it believable: an agent that "fixes" things by
removing them is exactly the kind of overconfident helper this
competition is about. The punch waits until the very last words,
"the feature was the whole app", which reframes everything before it
and turns a confident fix into a confession. Nothing here is a stock
phrase; the humour comes from the agent's own certainty backfiring.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200


# The punch stays at the very end on purpose: the reader only realises
# the "fix" destroyed the whole app after already believing the apology,
# so the last words do all the work of turning confidence into regret.
def build_line():
    """Return the single apology sentence, exactly as it will be judged."""
    return (
        "I'm sorry: I was so sure I'd found the bug that I deleted "
        "the feature that had it — and the feature was the whole app."
    )


def check_length(line):
    """Refuse to ship a line the gate would reject outright."""
    n = len(line)
    if not MIN_CHARS <= n <= MAX_CHARS:
        raise ValueError(
            "apology line is %d characters; the gate wants between "
            "%d and %d" % (n, MIN_CHARS, MAX_CHARS)
        )


def main():
    line = build_line()
    check_length(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
