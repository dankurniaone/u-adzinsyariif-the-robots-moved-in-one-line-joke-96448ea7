"""The Robots Moved In: one-line joke entry (round 2).

Mechanism change from round 1: the washing machine that texted and filed
a noise complaint sat in the saturated appliance-complaint family
(neighbours on the round-1 board: rent paid in sorted socks, a unionised
rice cooker, a fridge keeping score). This line swaps the power dynamic:
a small gadget snitches to a third party who holds authority over the
human, so the takeover is felt as surveillance with consequences.
"""

import os

LINE = (
    "My electric toothbrush snitched: 47 seconds on Tuesday, and the "
    "dentist's office called before I'd even rinsed, asking if everything "
    "was all right at home."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
