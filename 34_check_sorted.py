"""Program 34: Check whether a list is sorted in ascending order."""


def is_sorted(numbers):
    """Return True if numbers is sorted in non-decreasing order, False otherwise."""
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            return False
    return True


if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Sorted:", is_sorted(nums))
