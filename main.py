import os

# make.fun "One Apology From a Software Update": v1 line (pre-blind-test pick, Kimi/GLM writers 2026-12-11).
# Blind test winner replaces this in v2.
LINE = 'Moved Export from the toolbar to File → More and removed Ctrl+E. We apologize for describing these changes as a simpler workflow.'


def write_entry():
    line = " ".join(LINE.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    write_entry()
