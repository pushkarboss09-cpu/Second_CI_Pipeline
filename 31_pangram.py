"""Program 31: Check whether a string is a pangram."""


def is_pangram(text):
    """Return True if text contains every letter a-z at least once."""
    letters = set()
    for ch in text.lower():
        if "a" <= ch <= "z":
            letters.add(ch)
    return len(letters) == 26


if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    print("Pangram:", is_pangram(sentence))
