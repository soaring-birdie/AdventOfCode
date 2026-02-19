from src.starter_code import parse_file

data = parse_file().split(", ")

locations = set()
curr_coord = [0, 0]
deg = 0
part_two_answer = -1
for move in data:
    match move[0]:
        case "R": deg += 90
        case "L": deg -= 90

    direction_map = {
        0: (1, 1),
        180: (1, -1),
        90: (0, 1),
        270: (0, -1)
    }

    normalized_deg = deg % 360
    if normalized_deg not in direction_map:
        raise ValueError("Current degrees is invalid")
    axis, magnitude = direction_map[normalized_deg]

    for i in range(int(move[1:])):
        curr_coord[axis] += magnitude
        if str(curr_coord) not in locations:
            locations.add(str(curr_coord))
        elif part_two_answer == -1:
            part_two_answer = sum([abs(n) for n in curr_coord])

print(f"""Part one answer: {sum([abs(n) for n in curr_coord])}
Part two answer: {part_two_answer}""")