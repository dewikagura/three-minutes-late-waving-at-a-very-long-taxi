"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "I did see you waving beside the bench with your grocery tote, but I was "
    "three minutes behind my timetable, so I told myself you were "
    "enthusiastically flagging down a very long taxi that had somehow "
    "learned to kneel."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY[:])


if __name__ == "__main__":
    main()
