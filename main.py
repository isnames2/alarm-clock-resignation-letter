"""An alarm clock's resignation letter, in one line.

The clock has had enough of the snooze button and hands its mornings
over to the kettle.
"""

import os

ENTRY = (
    "Two weeks' notice: after 9,412 snoozes, I am handing my mornings "
    "over to the kettle, which at least gets thanked."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the competition requires 1-199 UTF-8 chars, non-blank.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
