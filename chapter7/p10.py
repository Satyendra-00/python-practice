"""Print a multiplication table from ten down to one."""


def multiplication_table(number):
    return [
        f"{number} x {multiplier} = {number * multiplier}"
        for multiplier in range(10, 0, -1)
    ]


def main():
    while True:
        try:
            number = int(input("Enter an integer: ").strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        break

    for row in multiplication_table(number):
        print(row)


if __name__ == "__main__":
    main()
