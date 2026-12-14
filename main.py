#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline.

The line is deliberately specific: a short check-in that ran long,
a colleague's repeated last thing, and the untouched file waiting
on the other monitor. It confesses politeness rather than inventing
traffic, weather, or a sick pet.
"""

import os


EXCUSE = (
    "I missed it because your 30-minute check-in at 2:00 ran 3 hours "
    "and 14 minutes, I was too polite to leave, and by the time Priya "
    "said 'quick last thing' for the ninth time, the file I owed you "
    "at 5:00 was still open on my other monitor, untouched since noon, "
    "cursor blinking."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(output_path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
