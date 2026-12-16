_COORDINATES = {}
_RELATIVE_COORDINATES = {}
_TARGET = "SHOVEL"

def part_one_answer(puzzle_input: str) -> str:
    lines = puzzle_input.split("\n")
    while lines:
        lines_copy = lines.copy()
        for l in lines_copy:
            if _execute_line(l):
                lines.remove(l)
        if _TARGET in _COORDINATES:
            return _stringify_coord(_COORDINATES[_TARGET])
    return ""

def _execute_line(line: str) -> bool:
    line = line.split(" ")
    target = line[0]
    if _is_line_coord(line):
        x, y = _parse_string_coord(line[-1])
        return _add_coord(target, coord=(x, y))
    elif _is_line_rel(line):
        x, y = _parse_string_coord(line[2])
        return _add_rel_coord(targets=(line[0], line[-1]), rel_coord=(x, y))
    else: # Line must state that a target is between two others
        return _add_between_coord(target=line[0], between_locations=(line[-3], line[-1]))

def _is_line_coord(line: list[str]) -> bool:
    return "," in line[-1]

def _is_line_rel(line: list[str]) -> bool:
    return line[-2] == "from"

def _stringify_coord(coord: tuple[int, int]) -> str:
    x, y = (str(n) for n in coord)
    return f"{x},{y}"

def _parse_string_coord(coord: str) -> tuple[int, int]:
    x, y = (int(n) for n in coord.split(","))
    return x, y

def _add_coord(target: str, coord: tuple[int, int]) -> bool:
    _COORDINATES[target] = coord
    return True

def _add_rel_coord(targets: tuple[str, str], rel_coord: tuple[int, int]) -> bool:
    """
    Helper function to add a relative coordinate
    :param targets: A tuple of strings in format [Place, relative to]
    :param rel_coord: A tuple of strings in the format [x offset, y offset]
    :return: Whether the insertion was successful
    """
    is_insertable = targets[1] in _COORDINATES
    if is_insertable:
        _COORDINATES[targets[0]] = _find_rel_coord(
            coord = (_COORDINATES[targets[1]]),
            rel_coord = rel_coord
        )
    return is_insertable

def _find_rel_coord(coord: tuple[str, str], rel_coord: tuple[int, int]) -> tuple[int, int]:
    x, y = int(coord[0]), int(coord[1])
    x += rel_coord[0]
    y += rel_coord[1]
    return x, y

def _add_between_coord(target: str, between_locations: tuple[str, str]) -> bool:
    """
    Helper function to add a coordinate which is between two coordinates
    :param target: The string name of the location
    :param between_locations: A tuple of strings in the format [location1, location2]
    :return: Whether the insertion was successful
    """
    l1, l2 = between_locations
    is_insertable = l1 in _COORDINATES and l2 in _COORDINATES
    if is_insertable:
        c1, c2 = _COORDINATES[l1], _COORDINATES[l2]
        _COORDINATES[target] = _find_between_coord(c1, c2)
    return is_insertable

def _find_between_coord(c1: tuple[int, int], c2: tuple[int, int]) -> tuple[int, int]:
    x, y = _average(c1[0], c2[0]), _average(c1[1], c2[1])
    if x != int(x) or y != int(y):
        raise TypeError("The coordinate between c1 and c2 must have an integer x and y value")
    else:
        coord = int(x), int(y)
        return coord

def _average(n1: int, n2: int) -> float | int:
    return (n1 + n2) / 2