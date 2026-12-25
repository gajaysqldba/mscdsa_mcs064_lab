"""
Session-16 | Question 33
Problem: Perform multiplication of two sparse matrices using (row, col) -> value dicts.
"""


def multiply_sparse_matrices(matA, matB, cols_A, rows_B):
    """Return a new sparse matrix dict representing matA * matB."""
    if cols_A != rows_B:
        raise ValueError("Cannot multiply: columns of A must equal rows of B.")

    result = {}

    for (r, k), valA in matA.items():
        for (rb, c), valB in matB.items():
            # Multiply only when column of A matches row of B
            if k == rb:
                result[(r, c)] = result.get((r, c), 0) + (valA * valB)

                # Remove entry if values cancelled out to 0
                if result[(r, c)] == 0:
                    del result[(r, c)]

    return result


def print_sparse_as_grid(mat, rows, cols):
    """Helper to display the sparse dictionary as a normal 2D grid."""
    for r in range(rows):
        row_vals = [str(mat.get((r, c), 0)) for c in range(cols)]
        print("  " + " ".join(row_vals))


if __name__ == "__main__":
    rows_A, cols_A = 2, 2
    rows_B, cols_B = 2, 2

    matA = {(0, 1): 3, (1, 0): 2}
    matB = {(1, 0): 4, (0, 1): 5}

    product = multiply_sparse_matrices(matA, matB, cols_A, rows_B)

    print("Matrix A:")
    print_sparse_as_grid(matA, rows_A, cols_A)
    print("Matrix B:")
    print_sparse_as_grid(matB, rows_B, cols_B)
    print("Product (dict):", product)
    print("Product (grid):")
    print_sparse_as_grid(product, rows_A, cols_B)