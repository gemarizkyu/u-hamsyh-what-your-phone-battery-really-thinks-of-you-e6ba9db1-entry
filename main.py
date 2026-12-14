"""Write one line from a phone battery at 3% charge to entry.txt.

Deterministic: the same line, byte for byte, on every run.
No randomness, no network, no clock, no input files.
"""

import os

LINE = (
    "3% left. You spent me on a 40-minute video of a man "
    "pressure-washing a driveway. He finished; I won't."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
