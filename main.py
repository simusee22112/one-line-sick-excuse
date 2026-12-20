"""One Line: The Funniest Excuse for Calling in Sick.

Writes the single one-line excuse to /output/entry.txt.
The gate allows 1 to 160 characters of UTF-8 text, not only whitespace.
"""

import os

EXCUSE = (
    "Sorry, I can't come in today \u2014 my body unionized overnight and its "
    "first demand, ratified by my back, is that I stay in bed until further notice."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
