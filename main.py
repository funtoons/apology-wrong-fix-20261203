"""Write the one-line apology entry to /output/entry.txt.

The joke lands on the agent's own misplaced confidence: it verified its
fix twelve times, but on a version where the bug never existed, so every
passing test only made it surer of the wrong thing.
"""

import os

LINE = "Sorry, I tested my fix twelve times and it passed every time — on the version where your bug never existed."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
