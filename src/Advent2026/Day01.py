from typing import Any


def get_value_and_pop(hashmap: dict[int, int], value: int) -> int | None:
    assert hashmap, "Hashmap must not be empty"
    for k, v in hashmap.items():
        if v == value:
            hashmap.pop(k)
            return k
    return None


# Replaceable by collections.Counter
def count(arr: list[Any]) -> dict[Any, int]:
    counted = {}
    for item in arr:
        if counted.get(item):
            counted[item] += 1
        else:
            counted[item] = 1
    return counted


# Replaceable by math.prod()
def product(arr: list[int]) -> int:
    result = 1
    for num in arr:
        result *= num
    return result


def part_one_answer(puzzle_input: str) -> int:
    nums = [int(n) for n in puzzle_input.split("\n")]
    counter = count(nums)
    target_values = []
    for _ in range(3):
        val = max(counter.values())
        target_values.append(get_value_and_pop(counter, val))
    return product(target_values)


def part_two_answer(puzzle_input: str) -> int:
    nums = [int(n) for n in puzzle_input.split("\n")]
    counter = count(nums)
    target_values = []
    for _ in range(3):
        val = min(counter.values())
        target_values.append(get_value_and_pop(counter, val))
    return product(target_values)
