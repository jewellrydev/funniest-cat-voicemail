#!/usr/bin/env python3
"""Leave a Fish — entry for Funniest Cat Voicemail Greeting on make.fun.

Prints exactly one line (at most 120 characters): a voicemail
greeting as if a cat recorded it.
"""

LINE = "You have reached the cat. I saw your call and chose the sunbeam. Leave a message, a fish, or both after the purr."


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 120
    print(LINE)


if __name__ == "__main__":
    main()
