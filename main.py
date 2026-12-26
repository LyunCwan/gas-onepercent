"""One Percent, One Last Line: a dying phone's final words, under 160 chars."""

import os

LINE = (
    "At 1%: tell my charger I loved her, delete 4,000 screenshots, "
    "and stop using my flashlight to look for me."
)


def main() -> None:
    assert len(LINE) < 160
    assert "\n" not in LINE  # last words, one line, punch at the end
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
