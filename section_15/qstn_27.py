"""
Session-15 | Question 27
Problem: Implement Heap Sort iteratively (no recursion).
"""


def sift_down(arr, n, root):
    """Push arr[root] down so the subtree stays a Max-Heap."""
    while True:
        largest = root          # Assume parent is the biggest
        left = 2 * root + 1     # Index of left child
        right = 2 * root + 2    # Index of right child

        # Check if left child exists and is bigger than current largest
        if left < n and arr[left] > arr[largest]:
            largest = left

        # Check if right child exists and is bigger than current largest
        if right < n and arr[right] > arr[largest]:
            largest = right

        # If parent is already the biggest, stop
        if largest == root:
            break

        # Swap parent with the bigger child, then keep checking from the new spot
        arr[root], arr[largest] = arr[largest], arr[root]
        root = largest


def heap_sort_iterative(arr):
    """Sort arr in-place in ascending order using Iterative Heap Sort."""
    n = len(arr)

    # Phase 1: Build a Max-Heap from the bottom up
    for i in range(n // 2 - 1, -1, -1):
        sift_down(arr, n, i)

    # Phase 2: Repeatedly move the max (arr[0]) to the back and shrink the heap
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(arr, end, 0)


if __name__ == "__main__":
    data = [4, 10, 3, 5, 1]
    print("Original:", data)
    heap_sort_iterative(data)
    print("Sorted:  ", data)