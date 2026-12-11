def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    star_map = []
    row = 0
    while row < dim:
        star_str = ''
        col = 0
        while col < dim:     
            if (row, col) in stars:
                star_str += '*'
            else:
                star_str += '.'
            col += 1
        star_map.append(star_str)
        row += 1
    return star_map



if __name__ == "__main__":
    print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))  # Expected: ['*..', '.*.', '..*']
    print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))  # Expected: ['.*.', '***', '.*.']
    print(constellation_mapper([], 2))  # Expected: ['..', '..']
    print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))  # Expected: ['*.', '.*']
    print(constellation_mapper([(0, 0), (5, 5)], 3))  # Expected: ['*..', '...', '...']
    print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))  # Expected: ['...', '***', '...']