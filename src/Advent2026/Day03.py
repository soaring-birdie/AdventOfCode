TREE = "#"
CORNERS = [
    (0, 0),
    (0, -1),
    (-1, 0),
    (-1, -1)
]


def get_square_area(
        grid: str | list[list[str]],
        side_len: int | None = None,
        start_pos: tuple[int, int] = (0, 0)
) -> list[list[str]]:
    if isinstance(grid, str):
        return [list(row) for row in grid.split("\n")]

    x, y = start_pos
    if not side_len:
        side_len = len(grid)
    return [row[x:x+side_len] for row in grid[y:y+side_len]]


def on_right(p: tuple[int, int], xy_bound: int) -> bool:
    return p[0] == xy_bound


def on_bottom(p: tuple[int, int], xy_bound: int) -> bool:
    return p[1] == xy_bound


def on_bottom_and_right(p1: tuple[int, int], p2: tuple[int, int], xy_bound: int) -> bool:
    return (on_right(p1, xy_bound) and on_bottom(p2, xy_bound)) or (on_right(p2, xy_bound) and on_bottom(p1, xy_bound))


def find_other_coordinates(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    """
    Given two points of a square, find the remaining two.
    :param p1: Point one
    :param p2: Point two
    :return: A pair of tuples which are the two coordinates
    """
    delta_x = abs(p1[0] - p2[0])
    delta_y = abs(p1[1] - p2[1])
    return (p1[0] + delta_y, p1[1] + delta_x), (p2[0] + delta_y, p2[1] + delta_x)


def is_corner_square(grid: list[list[str]]) -> bool:
    if len(grid) <= 1 or len(grid[0]) <= 1:
        return False
    for x, y in CORNERS:
        if grid[x][y] != TREE:
            return False
    return True


def num_rotated_squares(grid: list[list[str]]) -> int:
    num_squares = 0
    top_row = grid[0][1:-1]
    left_col = [row[0] for row in grid[1:-1]]
    for x, top_tile in enumerate(top_row, start=1):
        for y, left_tile in enumerate(left_col, start=1):
            if top_tile == TREE and left_tile == TREE:
                top_tile_pos, left_tile_pos = (x, 0), (0, y)
                p1, p2 = find_other_coordinates(top_tile_pos, left_tile_pos)
                xy_bound = len(grid) - 1
                if on_bottom_and_right(p1, p2, xy_bound):
                    bottom_tile, right_tile = grid[p1[1]][p1[0]], grid[p2[1]][p2[0]]
                    if bottom_tile == TREE and right_tile == TREE:
                        num_squares += 1
                        # print data and grid about rotated square found
                        # for row in grid:
                        #     print(row)
                        # print(f"at {top_tile_pos}, {left_tile_pos}, {p1}, {p2}")
    return num_squares


def get_all_square_areas(puzzle_input: str) -> list[list[list[str]]]:
    puzzle_input = get_square_area(puzzle_input)
    areas = []
    for y in range(len(puzzle_input) - 1): # Subtract one because squares cannot be to the left of tiles on the edge of the grid
        for x in range(len(puzzle_input) - 1):
            col_len = len(puzzle_input) - y
            row_len = len(puzzle_input[0]) - x
            side_len = min(col_len, row_len)
            for l in range(side_len, 1, -1):
                areas.append(get_square_area(puzzle_input, side_len=l, start_pos=(x, y)))
    return areas


def part_one_answer(puzzle_input: str) -> int:
    num_squares = 0
    for square in get_all_square_areas(puzzle_input):
        if is_corner_square(square):
            num_squares += 1
    return num_squares


def part_two_answer(puzzle_input: str) -> int:
    num_squares = 0
    for square in get_all_square_areas(puzzle_input):
        num_squares += num_rotated_squares(square)
        if is_corner_square(square):
            num_squares += 1
    return num_squares
