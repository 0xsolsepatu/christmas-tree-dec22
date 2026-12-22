"""The Christmas tree complains on Christmas morning."""

import os

ENTRY = (
    "Nobody refilled my water since Tuesday, the cat used me as a ladder, "
    "and now at 6 a.m. you want sparkle \u2014 I am a tree, not your "
    "unpaid night-shift chandelier."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
