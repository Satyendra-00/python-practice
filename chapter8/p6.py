"""Convert a finite length in inches to centimeters."""

from math import isfinite


def inch_to_cm(inches):
    if not isfinite(inches):
        raise ValueError("length must be a finite number")
    return inches * 2.54


def main():
    while True:
        try:
            inches = float(input("Enter length in inches: ").strip())
            centimeters = inch_to_cm(inches)
        except ValueError:
            print("Please enter a finite number.")
            continue
        break
    print(f"Length in cm: {centimeters}")


if __name__ == "__main__":
    main()
