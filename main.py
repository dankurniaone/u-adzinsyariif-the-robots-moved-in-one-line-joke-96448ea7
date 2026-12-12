import os

LINE = (
    "At dinner the speaker said 'Adding that to the list' three times. "
    "Nobody was making a list. There is a list now, and item one is my name."
)


def main():
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert LINE.strip(), "entry must not be whitespace-only"
    assert "\n" not in LINE, "entry must be one line"
    assert "  " not in LINE, "entry must not contain double spaces"
    assert LINE.endswith("."), "entry must end with a period"
    assert len(LINE.encode("utf-8")) == len(LINE), "entry must be plain ASCII"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
