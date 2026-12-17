"""Program 37: Rotate a string by k positions."""


def rotate_string(text, k):
    """Rotate text right by k positions (negative k rotates left)."""
    if not text:
        return ""
    shift = k % len(text)
    if shift == 0:
        return text
    return text[-shift:] + text[:-shift]


if __name__ == "__main__":
    s = input("Enter a string: ")
    steps = int(input("Enter k: "))
    print("Rotated:", rotate_string(s, steps))
