def parse_file() -> str:
    with open("../data.txt", "r") as file:
        return file.read()