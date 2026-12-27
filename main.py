"""The umbrella explains itself, first person, after the rain."""

import os

LINE = (
    "I didn't break in the rain — I retired early after one heroic gust "
    "turned me into modern art."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # modern art, formerly weather protection


if __name__ == "__main__":
    main()
