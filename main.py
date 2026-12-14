"""Write the one-line entry: a phone battery at 3% delivering its verdict."""

import os

ENTRY = (
    "You spent my whole charge googling 'how to be productive'; "
    "I'm not dying at 3%, I'm resigning."
)


def main() -> None:
    # Gate checks: one line, 25 words or fewer, 1-200 characters.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
