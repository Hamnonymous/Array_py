def binary_search(arr, key):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == key:
            print(f"Element {key} found at index {mid}.")
            return mid
        elif arr[mid] < key:
            left = mid + 1
        else:
            right = mid - 1
    print(f"Element {key} not found in the array.")
    return -1




arr = [1, 2, 3, 4, 5, 6, 7, 8]
key = 5
binary_search(arr, key)