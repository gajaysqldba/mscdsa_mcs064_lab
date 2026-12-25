"""
Session-13 | Question 22
Problem: Implement Binary Search (both iterative and recursive versions).
Note: Input array MUST be sorted.
"""


def binary_search_iterative(arr, target):
    """Iterative Binary Search: returns index of target, or -1 if not found."""
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid          # Found!
        elif target < arr[mid]:
            high = mid - 1      # Search left half
        else:
            low = mid + 1       # Search right half

    return -1  # Not found


def binary_search_recursive(arr, target, low, high):
    """Recursive Binary Search: returns index of target, or -1 if not found."""
    # Base case: search window is empty
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search_recursive(arr, target, low, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, high)


if __name__ == "__main__":
    arr = [10, 20, 30, 40, 50, 60, 70]
    target = 20

    idx_iter = binary_search_iterative(arr, target)
    idx_rec = binary_search_recursive(arr, target, 0, len(arr) - 1)

    print(f"Array: {arr}, Target: {target}")
    print(f"Iterative result: index {idx_iter}")
    print(f"Recursive result: index {idx_rec}")

    # Test missing element
    print(f"Search 99 (iterative): {binary_search_iterative(arr, 99)}")