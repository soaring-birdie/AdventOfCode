def parse_file(path: str) -> str:
    """
    Returns the contents of a file at path
    :param path: A string representing the target path
    :return: The contents of the file at path, stripped of leading and trailing whitespace
    """
    with open(path, "r") as file:
        return file.read().strip()