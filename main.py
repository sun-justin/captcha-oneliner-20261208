# SPDX-License-Identifier: MIT
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "Please select all the traffic lights. We already know you're human "
    "\u2014 we just wanted to see if you'd obey a checkbox."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
