"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

make.fun program/v1 entry: prints one recipe line, 200 characters
or fewer. The line also goes to /output/entry.txt when writable.
"""

import os

LINE = (
    "Butter the outside, low heat, two cheeses, "
    "press gently, rest one minute, then pull."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
