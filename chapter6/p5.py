"""Check whether a name appears in the sample list."""

NAMES = ("aman", "satyendra", "satyam", "satyam kumar")


def name_is_present(name, names=NAMES):
    normalized_name = name.strip().casefold()
    return any(normalized_name == candidate.strip().casefold() for candidate in names)


def main():
    name = input("Enter your name: ")
    if name_is_present(name):
        print("Your name is present in the list")
    else:
        print("Your name is not present in the list")


if __name__ == "__main__":
    main()
