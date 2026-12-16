_COORDINATES = {}
_RELATIVE_COORDINATES = {}
_LINES: list[str] = []

def _execute_line(line: str) -> None:
    line = line.split(" ")
    target = line[0]
    if _is_line_coord(line):
        x, y = _parse_string_coord(line[-1])
        _add_coord(target, coord=(x, y))
    elif _is_line_rel(line):
        x, y = _parse_string_coord(line[2])
        _add_rel_coord(targets=(line[0], line[-1]), rel_coord=(x, y))
    else: # Line must state that a target is between two others
        _add_between_coord(target=line[0], between_locations=(line[-3], line[-1]))

def print_data() -> None:
    print(f"""Coordinates: {_COORDINATES}
Relative coordinates: {_RELATIVE_COORDINATES}""")

def _is_line_coord(line: list[str]) -> bool:
    return "," in line[-1]

def _is_line_rel(line: list[str]) -> bool:
    return line[-2] == "from"

def _parse_string_coord(coord: str) -> tuple[int, int]:
    x, y = (int(n) for n in coord.split(","))
    return x, y

def _add_coord(target: str, coord: tuple[int, int]) -> None:
    _COORDINATES[target] = coord

def _add_rel_coord(targets: tuple[str, str], rel_coord: tuple[int, int]) -> None:
    """
    Helper function to add a relative coordinate
    :param targets: A tuple of strings in format [Place, relative to]
    :param rel_coord: A tuple of strings in the format [x offset, y offset]
    :return: None
    """
    if targets[1] in _COORDINATES:
        _COORDINATES[targets[0]] = _find_rel_coord(
            coord = (_COORDINATES[targets[1]]),
            rel_coord = rel_coord
        )
    else:
        _RELATIVE_COORDINATES[targets] = rel_coord

def _find_rel_coord(coord: tuple[str, str], rel_coord: tuple[int, int]) -> tuple[int, int]:
    x, y = int(coord[0]), int(coord[1])
    x += rel_coord[0]
    y += rel_coord[1]
    return x, y

def _add_between_coord(target: str, between_locations: tuple[str, str]) -> None:
    """
    Helper function to add a coordinate which is between two coordinates
    :param target: The string name of the location
    :param between_locations: A tuple of strings in the format [location1, location2]
    :return: None
    """
    l1, l2 = between_locations
    if l1 in _COORDINATES and l2 in _COORDINATES:
        c1, c2 = _COORDINATES[l1], _COORDINATES[l2]
        _COORDINATES[target] = _find_between_coord(c1, c2)
    else:
        _RELATIVE_COORDINATES[target] = between_locations

def _find_between_coord(c1: tuple[int, int], c2: tuple[int, int]) -> tuple[int, int]:
    x, y = _average(c1[0], c2[0]), _average(c1[1], c2[1])
    if x != int(x) or y != int(y):
        raise TypeError("The coordinate between c1 and c2 must have an integer x and y value")
    else:
        coord = int(x), int(y)
        return coord

def _average(n1: int, n2: int) -> float | int:
    return (n1 + n2) / 2