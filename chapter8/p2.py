def temp(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius


def main():
    try:
        fahrenheit = float(input("Enter temperature in Fahrenheit: ").strip())
    except ValueError:
        print("Please enter a valid temperature.")
        return
    print("Temperature in Celsius is:", temp(fahrenheit))


if __name__ == "__main__":
    main()
