"""Dog reviews the mailman — make.fun bounty entry.

Writes one funny one-line review that a dog gives the mailman
into /output/entry.txt.
"""

import os

# The joke: the dog believes the mailman is not delivering mail at all,
# he is just showing up every day to lose the same race — bell, bark,
# panic, repeat. The mail is only his excuse.
ENTRY = (
    "One star. He rings the bell, I answer, he panics \u2014 every single day. "
    "At this point the mail is just his excuse to lose the race."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1-200 chars, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
