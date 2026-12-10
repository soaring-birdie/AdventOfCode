DEFAULT_STATE = "0"
MULTIPLY = "*"
DIVIDE = "/"
CONVERT = "->"
OCTAL = "oct"
OCTAL_BASE = 8
BACKSPACE = "bksp"


def execute_instruction(display: str, instruction: str) -> str:
    instruction = instruction[1:-1]
    if instruction == BACKSPACE:
        return backspace(display)
    elif instruction == OCTAL:
        return octify(display)
    elif instruction[0] == MULTIPLY:
        return multiply(display, multiplier=instruction[1:])
    elif instruction[0] == DIVIDE:
        return divide(display, divisor=instruction[1:])
    elif instruction[1:-1] == CONVERT:
        return convert(display, target=instruction[0], change_to=instruction[-1])
    else:
        return standard_press(display, pressed=instruction)


def standard_press(display: str, pressed: str) -> str:
    if not display == DEFAULT_STATE:
        return display + pressed
    else:
        return pressed


def multiply(display: str, multiplier: str) -> str:
    return str(int(display) * int(multiplier))


def divide(display: str, divisor: str) -> str:
    return str(int(display) // int(divisor))


def convert(display: str, target: str, change_to: str) -> str:
    return display.replace(target, change_to)


# Can be replaced by using np.base_repr()
def change_base(num: int, new_base: int) -> int:
    """ Converts num from base-10 to new_base """
    if num == 0:
        return 0

    result = ""
    while num > 0:
        result += str(num % new_base)
        num //= new_base
    return int("".join(result[::-1]))


def octify(display: str) -> str:
    return str(change_base(num=int(display), new_base=OCTAL_BASE))


def backspace(display: str) -> str:
    if display == DEFAULT_STATE or len(display) == 1:
        return DEFAULT_STATE
    else:
        return display[:-1]


# Can be replaced by itertools.combinations
# Probably not a necessary function
def get_combinations(arr: list) -> list[list]:
    combinations = []
    for window_len in range(1, len(arr) + 1):
        for i in range(len(arr)):
            combinations.append(arr[i:i+window_len])
    return combinations


def part_one_answer(puzzle_input: str) -> int:
    puzzle_input = puzzle_input.split(" ")
    results = set()
    display = DEFAULT_STATE
    for i in puzzle_input:
        first_instruction = execute_instruction(display, instruction=i)
        for j in puzzle_input:
            second_instruction = execute_instruction(first_instruction, instruction=j)
            for k in puzzle_input:
                third_instruction = execute_instruction(second_instruction, instruction=k)
                results.add(int(third_instruction))
    return sum(results)


def part_two_answer(puzzle_input: str) -> int:
    pass