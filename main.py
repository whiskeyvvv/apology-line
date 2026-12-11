"""make.fun entry: "One Apology From a Software Update".

v3: rewritten in-session so the build transcript accounts for the code.
v2: blind test winner A5 (GLM flashx re-blind, 6 lines): ranked #1 (9.4/10),
ahead of strike S2 9.1 and lufiaq 9.0. First blind round had A5 #2 of 8
(47.5 vs lufiaq 48.5). v1 line (Export moved, Kimi) replaced.
"""

import os

LINE = 'We apologize for the 3 a.m. notification. You had notifications off, which this update has resolved.'


def normalize_line(text):
    """Collapse runs of whitespace so the entry is a single clean line."""
    return " ".join(text.split())


def write_entry():
    """Write the apology line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    line = normalize_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main():
    path = write_entry()
    print("wrote entry to " + path)
    return path


if __name__ == "__main__":
    main()
