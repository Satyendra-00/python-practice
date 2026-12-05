"""Remove list entries that match a word, ignoring case and whitespace."""

NAMES = ["rohan", "sohan", "mohan", "gohan", "tohan", "satyendra"]


def remove_word(items, word):
    normalized_word = word.strip().casefold()
    if not normalized_word:
        raise ValueError("word must not be empty")
    cleaned_items = []
    for item in items:
        cleaned_item = item.strip()
        if cleaned_item.casefold() != normalized_word:
            cleaned_items.append(cleaned_item)
    return cleaned_items


def main():
    print(remove_word(NAMES, "an"))


if __name__ == "__main__":
    main()
