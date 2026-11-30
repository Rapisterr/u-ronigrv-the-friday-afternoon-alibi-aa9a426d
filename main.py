"""The Friday Afternoon Alibi — one-line excuse entry.

Writes the winning blind-judged line to /output/entry.txt (the sealed gate:
UTF-8 text, 1-160 characters) and echoes it to stdout.
"""

import os

LINE = "I dropped the production database at 4:47 PM Friday, then marked the incident resolved, because the error log went quiet once there was nothing left to break."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
