"""Write the one-line phone-dies-at-1% joke to /output/entry.txt."""

import os

LINE = (
    "At 1%, I text my address before 'I love you' — if this dies, "
    "I'm just a person standing by a road, holding a mirror."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
