import os

# A ghost's five-star review of the haunted house.
# First seed, swapped in at T-15 after the confirmation round kept it
# first: the doorjamb height marks, a child ghost growing a quarter
# inch a year since 1911, shoes still off for the measuring.
LINE = (
    "Five stars. My favorite thing about haunting this house is the "
    "soft pine doorjamb by the kitchen stove, worn slick where four "
    "generations of hands have caught it. I have been six since 1911. "
    "Every September the family stands me against it, presses a ruler "
    "flat in my hair, licks the pencil, and marks. A quarter inch a "
    "year. I am five foot eight now. Nobody mentions it. They still "
    "make me take my shoes off."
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
