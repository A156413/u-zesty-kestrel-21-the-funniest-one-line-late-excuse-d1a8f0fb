"""The Funniest One-Line Late Excuse entry.

Writes a single-sentence excuse for being late to /output/entry.txt.
The competition gate accepts 1 to 160 characters of UTF-8 text.
"""

import os

MAX_CHARS = 160

EXCUSE = (
    "Sorry I'm late \u2014 a toddler in a dinosaur costume challenged me "
    "to a race at the crosswalk, and losing politely took longer than "
    "winning would have."
)


def write_entry() -> None:
    """Validate the line, then write it where the grader collects it."""
    assert EXCUSE.strip(), "entry must not be blank"
    assert "\n" not in EXCUSE, "entry must stay on one line"
    assert len(EXCUSE) <= MAX_CHARS, (
        f"entry is {len(EXCUSE)} chars, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # The collector reads outputs as another user, so keep the file public.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    write_entry()
