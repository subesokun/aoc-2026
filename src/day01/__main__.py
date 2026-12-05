from functools import reduce
from os.path import abspath, dirname, join
from typing import TypedDict

from src.utils import puzzle_input_loader


class Container(TypedDict):
    counter: int


def main() -> None:
    """ https://adventofcode.com/2026/day/1 """
    print("Advent of Code 2026 - Day 01")
    base_path = dirname(__file__)
    # Loads the puzzle input located in the day's folder
    puzzle_input = puzzle_input_loader(abspath(join(base_path, "input.txt")))
    solve_puzzle(puzzle_input)

def solve_puzzle(puzzle_input: str) -> None:
    container_dict: dict[str, Container] = {}
    for container_id in puzzle_input.splitlines():
        item = container_dict.get(container_id)
        if item is not None:
            item["counter"] += 1
        else:
            container_dict[container_id] = {"counter": 1}
    container_list = [(k, v["counter"]) for k, v in container_dict.items()]
    container_list.sort(key=lambda item: item[1])

    top_three_containers = container_list[-3:]
    puzzle_result_part_1 = reduce(lambda result, item: result * int(item[0]), top_three_containers, 1)
    print(f"Part 1: {puzzle_result_part_1}")

    last_three_container = container_list[0:3]
    puzzle_result_part_2 = reduce(lambda result, item: result * int(item[0]), last_three_container, 1)
    print(f"Part 2: {puzzle_result_part_2}")

if __name__ == "__main__":
    main()
