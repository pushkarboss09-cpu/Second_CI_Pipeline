"""Program 36: Find the most frequent element in a list."""


def most_frequent(items):
    """Return the most frequent element in items; raise ValueError if empty."""
    if not items:
        raise ValueError("Cannot find the most frequent element of an empty list.")
    counts = {}
    best_item = items[0]
    best_count = 0
    for item in items:
        counts[item] = counts.get(item, 0) + 1
        if counts[item] > best_count:
            best_count = counts[item]
            best_item = item
    return best_item


if __name__ == "__main__":
    raw = input("Enter elements separated by spaces: ").split()
    print("Most frequent:", most_frequent(raw))
