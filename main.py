"""Write one funny, realistic one-line prediction about the world in 2030.

The line bets on warmth plus a reversal: translation tech is believable by
2030, but the joke is Grandma weaponising it for fun rather than needing it.
"""

import os

LINE = (
    "By 2030, Grandma's hearing aids will translate the grandkids' slang "
    "— and she'll use it perfectly, just to watch them panic."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
