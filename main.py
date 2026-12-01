"""ECHOKEEPER — one-line game pitch for make.fun.

Writes the pitch line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to an "output" folder next to this script) and prints
the exact same line to stdout.
"""

import os

LINE = (
    "ECHOKEEPER: rewind shipwrecks as a lighthouse keeper "
    "\u2014 every sailor you save erases someone you love from memory."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "pitch must be one line"
    assert LINE == LINE.strip(), "pitch must not have leading/trailing space"
    assert len(LINE) <= 130, f"pitch is {len(LINE)} chars, over 130"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
