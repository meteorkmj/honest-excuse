"""The Honest Excuse (make.fun entry).

Writes one honest line (173/280 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# One honest line, no traffic, no sick pet: the pressure itself was late.
ENTRY = "Sorry — I saw the deadline, decided I work better under pressure, then discovered the pressure was also running late. It's 80% done; the last 20% is the part I was avoiding."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
