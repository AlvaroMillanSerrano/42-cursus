def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    intersection = set()
    for arr in lists:
        valid = True
        for num in arr:
            for arr_in in lists:
                if num not in arr_in:
                    valid = False
            if valid:
                intersection.add(num)
    return list(intersection)


if __name__ == "__main__":
    print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))  # Expected: [2, 3]
    print(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]))  # Expected: [4]
    print(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]))  # Expected: [1, 2, 3]
    print(list_intersection_finder([[1, 2, 3], [4, 5, 6]]))  # Expected: []
    print(list_intersection_finder([]))  # Expected: []
    print(list_intersection_finder([[1, 2, 3], []]))  # Expected: []
    print(list_intersection_finder([[5]]))  # Expected: [5]