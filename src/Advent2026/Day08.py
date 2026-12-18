def part_one_answer(puzzle_input: str) -> str:
    seed, start, length = _parse_puzzle_input(puzzle_input)
    start_index = start - 1
    password = _generate(seed, start)
    return password[start_index:start_index + length]

def _parse_puzzle_input(puzzle_input: str) -> list[str, int, int]:
    data = []
    for line in puzzle_input.split("\n"):
        piece = line.split(" ")[-1]
        if piece.isdigit():
            piece = int(piece)
        data.append(piece)
    return data

def _generate(seed: str, start: int) -> str:
    step = 1
    while start >= len(seed):
        seed = _do_step(step, seed)
        step += 1
    return seed

def _do_step(step_num: int, s: str) -> str:
    return s + s[step_num - 1:step_num + step_num - 1][::-1]