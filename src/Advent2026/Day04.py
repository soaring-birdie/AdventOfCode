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