"""Write the fridge's 3am text message to /output/entry.txt."""

import os

TEXT = (
    "You've opened me three times tonight just to stare. "
    "The leftover pasta is starting to think it's famous."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
