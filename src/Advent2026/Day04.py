WILDCARD = "?"


def is_matching(l1: str, l2: str) -> bool:
    return (l1 == WILDCARD or l2 == WILDCARD) or (l1 == l2)


def is_matching_strings(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        s1, s2 = s2, s1
    for l1, l2 in zip(s1, s2):
        if not is_matching(l1, l2):
            return False
    return True


def combined_match(s1: str, s2: str) -> str:
    if not is_matching(s1, s2):
        return ""
    return s2 if s1 == WILDCARD else s1


def find_least_instructions(s: str) -> int:
    for size in range(1, len(s)):
        full_string_match = True
        next_win1 = ""
        for i in range(0, len(s) - 1, size):
            win2_start = i + size
            win1 = s[i:win2_start] if not next_win1 else next_win1
            win2 = s[win2_start:win2_start+size]
            if not win2: # End of string
                break
            if not is_matching_strings(win1, win2):
                full_string_match = False
                break
            # TODO: Set next_win1 to the combined match of win1 and win2
        if full_string_match:
            return size
    return len(s)


def part_one_answer(puzzle_input: str) -> int:
    puzzle_input = puzzle_input.split("\n")
    for barcode in puzzle_input:
        print(find_least_instructions(barcode))