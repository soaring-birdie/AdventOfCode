from collections import Counter

waypoint_pattern = "roygbv"


# Replaceable by str.index()
def get_distance(arr: list, target: str) -> int:
    """
    Returns the index of the first instance after index 0 of target in arr
    :param arr: The list the target is being searched in
    :param target: Value being searched for
    :return: Returns -1 if the element isn't in the list
    """
    for index, point in enumerate(arr[1:], start=1):
        if point == target:
            return index
    return -1


def get_longest_distance(arr: list, possible_letters: set) -> tuple[int, str]:
    longest_distance = 0
    farthest_letter = ""
    for letter in possible_letters:
        current_distance = get_distance(arr, letter)
        if current_distance > longest_distance:
            longest_distance = current_distance
            farthest_letter = letter
    return longest_distance, farthest_letter


def part_one_answer(puzzle_input: str) -> int:
    puzzle_input = list(puzzle_input)
    waypoints = list(waypoint_pattern * 2)
    result = 0
    for i in puzzle_input:
        distance = get_distance(waypoints[result % 6:], i)
        result += distance
    return result


def part_two_answer(puzzle_input: str) -> int:
    puzzle_input = list(puzzle_input)
    waypoints = list(waypoint_pattern * 2)

    counted = Counter(puzzle_input)
    unique_letters = set(counted.keys())
    num_unique_letters = len(unique_letters)

    letter_switch_distance = 0
    for _ in range(num_unique_letters):
        distance, letter = get_longest_distance(waypoints[letter_switch_distance % 6:], possible_letters=unique_letters)
        unique_letters.remove(letter)
        letter_switch_distance += distance
    repeated_letter_distance = 6 * (len(puzzle_input) - num_unique_letters)

    return letter_switch_distance + repeated_letter_distance
