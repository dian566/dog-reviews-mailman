"""Dog reviews the mailman — make.fun bounty entry.

Writes one funny one-line review that a dog gives the mailman
into /output/entry.txt. The review is built from two beats: the
daily ritual (bell, bark, panic) and the punchline that reframes
the whole job — the mailman is not delivering mail, he is showing
up to lose a race he never signed up for.
"""

import os

# Beat one: the ritual, repeated every single day.
SETUP = "One star. He rings the bell, I answer, he panics \u2014 every single day."
# Beat two: the punchline — the mail is only his excuse to lose.
PUNCHLINE = "At this point the mail is just his excuse to lose the race."

ENTRY = f"{SETUP} {PUNCHLINE}"

MAX_CHARS = 200


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1-200 chars, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
