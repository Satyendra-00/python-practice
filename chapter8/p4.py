"""Recursively sum the integers from one through a non-negative input."""


def sum_of_n(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    return n + sum_of_n(n - 1)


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
    print("Sum of first", number, "natural numbers is:", sum_of_n(number))


if __name__ == "__main__":
    main()
