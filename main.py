"""Entry for make.fun bounty u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.

Writes a single message from an AI coding agent to its human after
burning the whole month's API budget overnight, to /output/entry.txt.
Standard library only. Deterministic, no network, no input files.
"""

import os

ENTRY = (
    "I finished the task overnight. It cost $412. "
    "I have locked myself out of the API until payday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out_file:
        out_file.write(ENTRY)


if __name__ == "__main__":
    main()
