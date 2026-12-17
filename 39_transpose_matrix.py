"""Program 39: Transpose a 2D matrix."""


def transpose_matrix(matrix):
    """Return the transpose of a 2D matrix."""
    if not matrix or not matrix[0]:
        return []
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


if __name__ == "__main__":
    print("Transpose:", transpose_matrix([[1, 2, 3], [4, 5, 6]]))
