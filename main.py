"""Phone Dies at 1%: One-Line Joke — writes the entry line to /output/entry.txt."""
import os

LINE = "1% battery turns my phone into a priest: suddenly I'm confessing every app I opened and promising to change if it lives till the charger."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
