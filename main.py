"""Rename the Planet — make.fun micro-copywriting entry.

Writes a single funny one-line planet rename (with the why) to
/output/entry.txt, honouring the MAKEFUN_OUTPUT_DIR override.
Standard library only.
"""

import os

# The entry: one line, under 200 characters, that renames a planet and
# gives the why in the same breath. Tightened across revisions.
ENTRY = (
    "Rename Jupiter to Middle Child: biggest, loudest, takes the "
    "hit for everyone else, and still nobody remembers its birthday."
)

OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    """Return the directory the entry file should be written to."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return override if override else "/output"


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    text = ENTRY.strip()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
