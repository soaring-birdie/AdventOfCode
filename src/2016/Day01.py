from src.starter_code import parse_file

data = parse_file().split(", ")

locations = set()
curr_coord = [0, 0]
degrees = 0
part2_answer = -1
for move in data:
    match move[0]:
        case "R": degrees += 90
        case "L": degrees -= 90

    axis: int
    direction: int
    match degrees % 360:
        case 0:
            axis = 1
            direction = 1
        case 180:
            axis = 1
            direction = -1
        case 90:
            axis = 0
            direction = 1
        case 270:
            axis = 0
            direction = -1
        case _:
            raise ValueError("Current degrees is invalid")

    for i in range(int(move[1:])):
        curr_coord[axis] += direction
        if str(curr_coord) not in locations:
            locations.add(str(curr_coord))
        elif part2_answer == -1:
            part2_answer = sum([abs(n) for n in curr_coord])

print(f"""Part one answer: {sum([abs(n) for n in curr_coord])}
Part two answer: {part2_answer}""")