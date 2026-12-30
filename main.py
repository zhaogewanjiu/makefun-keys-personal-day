"""One-sentence excuse spoken by the keys, for the make.fun bounty
"Your Keys Locked Themselves Inside - One-Sentence Excuse".

The gate is 1-200 characters and a single sentence; the entry below
is exactly 186 characters.
"""

import os

LINE = "The spare key gets a drawer, a label, and a neighbor named Carol; I get sat on, dropped in soup, and blamed — so today, after six years, I'm taking a personal day on the kitchen counter."
CAP = 200


def main() -> None:
    assert len(LINE) == 186, f"expected 186 chars, got {len(LINE)}"
    assert len(LINE) <= CAP, f"line exceeds the {CAP}-character cap"
    assert LINE.endswith("."), "the sentence must end with a period"
    assert ". " not in LINE, "only one sentence is allowed"

    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
