"""
Session-14 | Question 25
Problem: Implement Merge Sort using divide-and-conquer strategy (Iterative / Bottom-Up).
"""


def merge(arr, left, mid, right):
    """Merge two sorted subarrays: arr[left..mid] and arr[mid+1..right]."""
    left_half = arr[left : mid + 1]
    right_half = arr[mid + 1 : right + 1]

    i = 0       # Pointer for left_half
    j = 0       # Pointer for right_half
    k = left    # Pointer for main array arr

    # Compare front elements and copy the smaller one back into arr
    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            arr[k] = left_half[i]
            i += 1
        else:
            arr[k] = right_half[j]
            j += 1
        k += 1

    # Copy any remaining elements from left_half
    while i < len(left_half):
        arr[k] = left_half[i]
        i += 1
        k += 1

    # Copy any remaining elements from right_half
    while j < len(right_half):
        arr[k] = right_half[j]
        j += 1
        k += 1


def merge_sort_iterative(arr):
    """Sort arr in-place using Bottom-Up (Iterative) Merge Sort."""
    n = len(arr)
    size = 1  # Start with sorted subarrays of size 1

    while size < n:
        # Pick starting index of each pair of subarrays of current size
        for left in range(0, n, 2 * size):
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)

            # Only merge if there is a right subarray to merge with
            if mid < right:
                merge(arr, left, mid, right)

        size *= 2  # Double the subarray size for the next pass


if __name__ == "__main__":
    data = [38, 27, 43, 3]
    print("Original:", data)

    merge_sort_iterative(data)
    print("Sorted:  ", data)