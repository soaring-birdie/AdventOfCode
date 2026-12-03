TREE = "#"


def get_square(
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


def is_potential_square(grid: list[list[str]]) -> bool:
    """
    Checks the borders of the grid to see if each side has a tree
    :param grid: The grid being searched
    :return: Whether the square could have a potential square on its border
    """
    pass


def is_square(grid: list[list[str]]) -> bool:
    if len(grid) <= 1 or len(grid[0]) <= 1:
        return False
    corner_pos = [
        (0, 0),
        (0, -1),
        (-1, 0),
        (-1, -1)
    ]
    for x, y in corner_pos:
        if grid[x][y] != TREE:
            return False
    return True


def part_one_answer(puzzle_input: str) -> int:
    puzzle_input = get_square(puzzle_input)
    num_squares = 0
    for y in range(len(puzzle_input) - 1): # Subtract one because squares cannot be to the left of tiles on the edge of the grid
        for x in range(len(puzzle_input) - 1):
            col_len = len(puzzle_input) - y
            row_len = len(puzzle_input[0]) - x
            side_len = min(col_len, row_len)
            for l in range(side_len, 1, -1):
                curr_square = get_square(puzzle_input, l, start_pos=(x, y))
                if is_square(curr_square):
                    num_squares += 1
    return num_squares


def part_two_answer(puzzle_input: str) -> int:
    pass