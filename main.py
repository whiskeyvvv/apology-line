import os

# A ghost's five-star review of the haunted house.
# Second seed, revised in session: the extra window, the cold linen
# cupboard, and the ninth footstep the owners almost count.
LINE = (
    "I died in 1911, when the east bedroom had three windows. "
    "Renovation gave it four, so I have spent 114 years walking "
    "through the extra one. Five stars. The linen cupboard holds "
    "61 degrees in July, deep enough for two widows and my "
    "unfinished sentence. Upstairs the owners count eight footsteps. "
    "There are nine. I pause on the last one so they can catch up."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
