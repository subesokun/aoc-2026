def puzzle_input_loader(file_path: str) -> str:
    """Loads AoC puzzle input"""

    with open(file_path, "r") as file:
        return file.read()
