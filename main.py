"""GPS joke entry: writes one GPS one-liner to entry.txt.

The line is written by this program itself; no input files are read.
"""
import os

# The joke works because the GPS stays upbeat instead of apologising —
# it congratulates you for arriving somewhere it cannot even name.
# The joke line, authored in this session (revised once: tightened the
# punchline so the GPS stays cheerful and confident while admitting defeat).
LINE = "You have arrived at your destination. I have no idea where that is, but congratulations \u2014 we made it anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
