"""Entry script for the make.fun 'One Sentence: The Text Message You Wish You Had Sent' competition."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    'The text I wish I\'d sent: "Read it again, slowly this time, '
    'and pretend you\'re the one who has to fix it."'
)


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
