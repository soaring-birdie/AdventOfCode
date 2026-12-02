from src.starter_code import parse_file

data = parse_file("../data.txt")


# List version of the str.index() method
def get_distance(waypoints: list, target: str) -> int:
    """
    :param waypoints: Input list
    :param target: Value being searched
    :return: The distance between the start of the waypoints and the next instance of target
    """
    for index, point in enumerate(waypoints):
        if point == target:
            return index
    return -1


print(get_distance(list(data), target="r"))