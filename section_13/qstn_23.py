"""
Session-13 | Question 23
Problem: Implement Selection Sort.
"""


def selection_sort(arr):
    """Sort the list in-place in ascending order using Selection Sort."""
    n = len(arr)

    for i in range(n - 1):
        min_idx = i

        # Find the index of the minimum element in the remaining unsorted part
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        # Swap the found minimum with the first unsorted element
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print("Original:", data)

    selection_sort(data)
    print("Sorted:  ", data)