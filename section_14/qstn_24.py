"""
Session-14 | Question 24
Problem: Implement Insertion Sort.
"""


def insertion_sort(arr):
    """Sort the list in-place in ascending order using Insertion Sort."""
    n = len(arr)

    for i in range(1, n):
        key = arr[i]       # The current element to insert into the sorted left part
        j = i - 1          # Start comparing from the last element of the sorted part

        # Shift elements greater than key one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert key into its correct position
        arr[j + 1] = key


if __name__ == "__main__":
    data = [30, 10, 40, 20]
    print("Original:", data)

    insertion_sort(data)
    print("Sorted:  ", data)