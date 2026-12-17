"""Program 40: Find the Greatest Common Divisor (GCD) of two integers."""


def gcd(a, b):
    """Return the non-negative greatest common divisor of a and b."""
    x = abs(a)
    y = abs(b)
    while y != 0:
        x, y = y, x % y
    return x


if __name__ == "__main__":
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    print("GCD:", gcd(num1, num2))
