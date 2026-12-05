"""Reject comments containing any of the configured blocked phrases."""

import re

BLOCKED_PHRASES = ("have a lot of money", "buy now", "chutiya")


def contains_blocked_phrase(message):
    normalized = message.casefold()
    return any(
        re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", normalized)
        for phrase in BLOCKED_PHRASES
    )


def main():
    message = input("Enter your comment: ")
    if contains_blocked_phrase(message):
        print("This comment is not allowed")
    else:
        print("This comment is allowed")


if __name__ == "__main__":
    main()
