"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's voice, to /output/entry.txt.
The line pairs the Moon's oldest concrete work — pulling Earth's
tides — with the one change it has watched humans make to the night:
filling it with their own lights.
"""

import os

LINE = (
    "I taught your oceans to breathe in tides; you filled the night "
    "with lights, then looked up and complained I had grown distant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
