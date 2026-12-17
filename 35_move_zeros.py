"""Program 35: Move all zeros in a list to the end."""


def move_zeros(numbers):
    """Return a new list with all zeros moved to the end, keeping relative order."""
    non_zeros = [x for x in numbers if x != 0]
    zeros = [0] * (len(numbers) - len(non_zeros))
    return non_zeros + zeros


if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Moved:", move_zeros(nums))
