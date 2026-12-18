"""The Funniest Excuse for Missing a Meeting.

Writes one single-sentence excuse to /output/entry.txt.
"""

import os

# The excuse, revised for delivery: it starts as a plain confession, then
# the closing words turn it back on the speaker. "A less organized version
# of me" is funnier and more self-deprecating than blaming someone else,
# it owns the mistake the way a boss would want to hear, and the whole
# line still sounds like something a person would really say out loud.
EXCUSE = (
    "I dismissed all three meeting reminders because I assumed "
    "they were for a less organized version of me."
)


def main() -> None:
    # Guard the contest limits: one sentence, at most 20 words, 150 chars.
    assert len(EXCUSE.split()) <= 20
    assert 1 <= len(EXCUSE) <= 150
    assert EXCUSE.strip()

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        # Local fallback so the program still runs outside the grader.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
