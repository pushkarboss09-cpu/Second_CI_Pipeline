"""Program 32: Count the number of words in a sentence."""


def count_words(sentence):
    """Return the number of whitespace-separated words in sentence."""
    return len(sentence.split())


if __name__ == "__main__":
    text = input("Enter a sentence: ")
    print("Word count:", count_words(text))
