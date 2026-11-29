"""Sum the integers from zero through a non-negative input."""


def sum_to(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    return number * (number + 1) // 2


def main():
    while True:
        try:
            number = int(input("Enter a non-negative integer: ").strip())
            if number < 0:
                raise ValueError
        except ValueError:
            print("Please enter a whole number that is zero or greater.")
            continue
        break
    print(sum_to(number))


if __name__ == "__main__":
    main()
