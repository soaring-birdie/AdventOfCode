def part_one_answer(puzzle_input: str) -> str:
    # TODO: parse puzzle_input to pass into _generate()
    password = _generate(seed=1, start=1)

def _generate(seed: str, start: int) -> str:
    step = 1
    while start >= len(seed):
        seed = _do_step(step, seed)
        step += 1
    return seed

def _do_step(step_num: int, s: str) -> str:
    return s + s[step_num - 1:step_num + step_num - 1][::-1]