"""Cat's one-line review of its human's life choices.

Writes exactly one line to /output/entry.txt, deterministically.
"""

import os

ENTRY = (
    "My human traded his twenties for a promotion, his money for rent, "
    "and his evenings for me. Only one was a good investment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
