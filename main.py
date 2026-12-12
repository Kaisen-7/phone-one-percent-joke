"""Phone dies at 1%: one-line joke — writes the entry to /output/entry.txt."""
import os

LINE = (
    "1% battery turns my phone into a priest: suddenly I'm confessing "
    "every app I opened and promising to change if it lives till the charger."
)


def main() -> None:
    # Gate: one line of 1-140 characters, checked before writing.
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
    assert "\n" not in LINE, "entry must stay on one line"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
