"""Calculate the factorial of a non-negative integer."""


def factorial(number):
    if number < 0:
        raise ValueError("factorial is not defined for negative integers")
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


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
    print("The factorial of", number, "is", factorial(number))


if __name__ == "__main__":
    main()
