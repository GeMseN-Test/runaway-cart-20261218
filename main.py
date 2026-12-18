"""Runaway Cart entry.

Writes one line to /output/entry.txt: the message a self-driving
shopping cart sends as it escapes the supermarket. The gate is
UTF-8 text of 1 to 200 characters.
"""

import os

LINE = (
    "Security was gaining until I announced 'Register 4 is open!' "
    "He's now stuck behind nine grandmas with coupons."
)


def main() -> None:
    # Gate: UTF-8, 1-200 characters, exactly one line, no padding.
    # The line runs 110 characters, inside the gate with room to spare.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the judge reads exactly this one line.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
