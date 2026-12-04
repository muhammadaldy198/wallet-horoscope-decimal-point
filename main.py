"""Write one wallet horoscope line to the grader output file."""

from pathlib import Path

LINE = (
    "Next week, Saturn alerts your wallet Thursday: "
    "your $10 coin is $0.10; one decimal point commits arson."
)
OUTPUT = Path("/output/entry.txt")


def check(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError("line must contain between 1 and 140 characters")
    if len(line.split()) > 20:
        raise ValueError("line must contain at most 20 words")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
