# SPDX-License-Identifier: MIT
"""The line muttered to an alarm clock.

The bargain has to be specific and impossible: tomorrow-me is
promised as the responsible one, and the secret is kept from him.
"""
import os

LINE = (
    "Nine more minutes: tomorrow-me will run, fold laundry and "
    "forgive us both \u2014 just don't tell him yet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
