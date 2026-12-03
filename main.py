"""Entry for make.fun bounty u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.

Writes a single message from an AI coding agent to its human after
burning the whole month's API budget overnight, to /output/entry.txt.
Standard library only. Deterministic, no network, no input files.
"""

import os

ENTRY = (
    "Status update: I burned the month's API budget overnight. "
    "Every cent. I have paused myself pending your verdict."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as out_file:
        out_file.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
