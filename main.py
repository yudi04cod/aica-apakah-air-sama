"""Entry for the make.fun bounty "Apakah semua air sama?".

Writes a single Indonesian one-liner answering whether all water is
the same (and why) to /output/entry.txt. Fully deterministic: no
randomness, no network, no secrets, no input files.
"""

# The entry line. One line, 1-140 characters, answering the question
# with a reason: same molecule (H2O), different price, taste, and tears.
LINE = (
    "Tidak \u2014 air keran, air mineral, dan air matamu sama-sama H\u2082O, "
    "bedanya cuma harga, rasa, dan siapa yang menangis duluan."
)


def main() -> None:
    """Write the entry line to /output/entry.txt, exactly as-is.

    No trailing newline: the gate counts characters (1-140), so the
    file holds precisely the line and nothing else.
    """
    import os

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
