"""
Session-16 | Question 32
Problem: Perform addition of two sparse matrices using (row, col) -> value dictionaries.
"""


def add_sparse_matrices(mat1, mat2, rows, cols):
    """Return a new sparse matrix dict representing mat1 + mat2."""
    result = dict(mat1)  # Start with a copy of the first matrix

    for pos, val in mat2.items():
        result[pos] = result.get(pos, 0) + val

        # Remove entry if values cancelled out to 0
        if result[pos] == 0:
            del result[pos]

    return result


def print_sparse_as_grid(mat, rows, cols):
    """Helper to display the sparse dictionary as a normal 2D grid."""
    for r in range(rows):
        row_vals = [str(mat.get((r, c), 0)) for c in range(cols)]
        print("  " + " ".join(row_vals))


if __name__ == "__main__":
    rows, cols = 3, 3
    mat1 = {(0, 1): 5, (1, 2): 3}
    mat2 = {(0, 1): -5, (2, 0): 4}

    total = add_sparse_matrices(mat1, mat2, rows, cols)

    print("Matrix 1:")
    print_sparse_as_grid(mat1, rows, cols)
    print("Matrix 2:")
    print_sparse_as_grid(mat2, rows, cols)
    print("Sum (dict):", total)
    print("Sum (grid):")
    print_sparse_as_grid(total, rows, cols)