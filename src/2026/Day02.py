from src.starter_code import parse_file

data = parse_file("../data.txt")

program = "obbvb"


# List version of the str.index() method
def get_distance(waypoints: list, target: str) -> int:
    """
    Returns the index of the first instance after index 0 of target in waypoints
    :param waypoints: Input list
    :param target: Value being searched
    :return: Returns -1 if the waypoint isn't in the list
    """
    for index, point in enumerate(waypoints[1:], start=1):
        if point == target:
            return index
    return -1


def part_one_answer(puzzle_input: list) -> int:
    result = 0
    for i in program:
        distance = get_distance(puzzle_input, target=i)
        result += distance
        puzzle_input = puzzle_input[distance:]
    return result


print(part_one_answer(list(data)))