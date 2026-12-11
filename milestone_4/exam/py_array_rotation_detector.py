def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) == len(arr2):
        index = len(arr1) - 1
        while index  > -1:
            if arr2 == arr1[index:] + arr1[:index]:
                return True
            index -= 1
    return arr1 == arr2

if __name__ == "__main__":
    print(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))  # Expected: True
    print(array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4]))  # Expected: True
    print(array_rotation_detector([1, 2, 3], [3, 2, 1]))  # Expected: False
    print(array_rotation_detector([1, 2], [1, 2, 3]))  # Expected: False
    print(array_rotation_detector([], []))  # Expected: True
