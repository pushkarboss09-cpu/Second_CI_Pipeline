"""Program 38: Find the missing number in 0..n using XOR."""


def find_missing_number(numbers):
    """Return the missing number from 0..n using bitwise XOR."""
    xor_result = 0
    for i in range(len(numbers) + 1):
        xor_result ^= i
    for num in numbers:
        xor_result ^= num
    return xor_result


if __name__ == "__main__":
    nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    print("Missing number:", find_missing_number(nums))
