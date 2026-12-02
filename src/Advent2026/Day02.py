# Replaceable by the str.index() method
def get_distance(arr: list, target: str) -> int:
    """
    Returns the index of the first instance after index 0 of target in arr
    :param arr: The list the target is being searched in
    :param target: Value being searched for
    :return: Returns -1 if the element isn't in the list
    """
    for index, point in enumerate(arr[1:], start=1):
        print(point)
        if point == target:
            print(f"found {target} after {index}")
            return index
    return -1


def part_one_answer(puzzle_input: str) -> int:
    waypoint_pattern = "roygbv"
    waypoints = list(waypoint_pattern * 2)
    puzzle_input = list(puzzle_input)
    result = 0
    for i in puzzle_input:
        print(waypoints[result % 6:])
        distance = get_distance(waypoints[result % 6:], i)
        result += distance
    return result