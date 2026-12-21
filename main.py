"""Text from dad entry."""

from pathlib import Path

TEXT = (
    "Dad: 'Your mother says hi. The Wi-Fi is broken. "
    "Also, this is your mother — Dad lost his phone in the fridge.'"
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")
    print(TEXT.strip())


if __name__ == "__main__":
    main()
