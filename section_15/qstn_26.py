"""
Session-15 | Question 26
Problem: Implement Quick Sort iteratively using an explicit stack.
"""


def partition(arr, low, high):
    """Lomuto partition: places pivot (arr[high]) in its final sorted spot."""
    pivot = arr[high]
    i = low - 1  # Wall marking the end of elements <= pivot

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort_iterative(arr):
    """Sort arr in-place using Quick Sort with an explicit stack."""
    if len(arr) <= 1:
        return

    stack = [(0, len(arr) - 1)]

    while stack:
        low, high = stack.pop()

        if low < high:
            p = partition(arr, low, high)

            # Push left subarray if it has at least 2 elements
            if p - 1 > low:
                stack.append((low, p - 1))

            # Push right subarray if it has at least 2 elements
            if p + 1 < high:
                stack.append((p + 1, high))


if __name__ == "__main__":
    data = [10, 80, 30, 90, 40]
    print("Original:", data)
    quick_sort_iterative(data)
    print("Sorted:  ", data)