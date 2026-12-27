"""Umbrella broke in the rain, one sentence."""

import os

LINE = "I didn't break in the rain — I retired early after one heroic gust turned me into modern art."


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if destination:
        os.makedirs(destination, exist_ok=True)
        entry_path = os.path.join(destination, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as stream:
            stream.write(LINE + "\n")
    print(LINE)  # retired into rainy sculpture


if __name__ == "__main__":
    main()
