WILDCARD = "."


def is_matching(l1: str, l2: str) -> bool:
    return (l1 == WILDCARD or l2 == WILDCARD) or l1 == l2