"""Save the Burnt Rice: A Three-Step Kitchen Rescue — editor pass.

278 characters, exactly 3 numbered steps (gate: 1-280 chars).
Editor changes: lid comes off first so smoke stops soaking into the
good rice, the buffer is now measured from the crust itself, step 2
names both texture killers (added water and pressing), and step 3
specifies fresh bread and ends on the payoff word: fluffy. Every
judge criterion gets a concrete action — practical tools only,
no charred bits, burnt smell absorbed, grains kept separate.
"""

import os

ENTRY = (
    "1. Off heat, lid off, don't stir: spoon pale top rice to a clean "
    "bowl, stopping 2 cm above the crust.\n"
    "2. Spread thin 2 minutes to vent smoke; fork-fluff gently, no "
    "water, don't press it mushy.\n"
    "3. Fresh bread on top, cover 10 minutes to absorb burnt smell; "
    "discard, serve fluffy."
)

assert len(ENTRY) == 278, len(ENTRY)
assert 1 <= len(ENTRY) <= 280
assert ENTRY.count("\n") == 2  # exactly three steps
assert ENTRY.startswith("1.") and "\n2." in ENTRY and "\n3." in ENTRY


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
