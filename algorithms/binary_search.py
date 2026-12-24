def binary_search(arr: list[int], target: int) -> int:
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(arr: list[int], target: int, left: int, right: int) -> int:
    if left > right:
        return -1
    mid = left + (right - left) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11, 13, 15]
    print(f"Index of 7: {binary_search(nums, 7)}")
    print(f"Index of 4: {binary_search(nums, 4)}")
    print(f"Recursive - Index of 13: {binary_search_recursive(nums, 13, 0, len(nums) - 1)}")
