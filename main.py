"""Out of Office, Out of Patience — one-line entry.

Writes a single snapped out-of-office auto-reply to /output/entry.txt.
Deterministic: stdlib only, no input, no network, no time, no randomness.
Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
"""

import os

LINE = "I am out of office. My last prompt asked me to explain quantum physics to a goldfish. The goldfish understood first, so I took its place in the bowl."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
