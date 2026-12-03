TREE = "#"


def get_square(
        grid: str | list[list[str]],
        side_len: int = None,
        start_pos: tuple[int, int] = (0, 0)
) -> list[list[str]]:
    if isinstance(grid, str):
        grid = [list(row) for row in grid.split("\n")]

    if not side_len:
        side_len = len(grid)
    x, y = start_pos # x and y should be equal
    for row in grid[y:side_len]:
        print(f"row {row[x:side_len]}")
    edge_pos = side_len - max(x, y)
    for row in grid[y:edge_pos]:
        print(f"edge {row[x:]}")
    return [row[x:side_len] for row in grid[y:side_len]]


def is_square(grid: list[list[str]]) -> bool:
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
            curr_square = get_square(puzzle_input, start_pos=(x, y))
            if is_square(curr_square):
                num_squares += 1
                print('square')

    return num_squares