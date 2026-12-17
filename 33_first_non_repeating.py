"""Program 33: Find the first non-repeating character in a string."""


def first_non_repeating(text):
    """Return the first character with frequency 1 in text, or None if none exists."""
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in text:
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    s = input("Enter a string: ")
    print("First non-repeating:", first_non_repeating(s))
