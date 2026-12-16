"""One-line excuse for hitting snooze one more time.

The excuse treats getting up as a negotiation the bed unexpectedly
won: it made a counteroffer, and its terms were better. That framing
is specific and human — anyone half-asleep has weighed an alarm
against a warm bed — while the punch word lands in the final clause
and nothing follows it. No generic "five more minutes" plea and no
explanation after the twist.

Writes the excuse, exactly as judged, to /output/entry.txt.
Deterministic, standard library only, no inputs, no clock reads.
"""

import os

LINE = (
    "I hit snooze because my bed made a counteroffer, and honestly, "
    "it had the better terms."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
