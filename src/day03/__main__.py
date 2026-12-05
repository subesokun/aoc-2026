from functools import reduce
from os.path import abspath, dirname, join

from src.utils import puzzle_input_loader


def main() -> None:
    """ https://adventofcode.com/2026/day/3 """
    print("Advent of Code 2026 - Day 03")
    base_path = dirname(__file__)
    # Loads the puzzle input located in the day's folder
    puzzle_input = puzzle_input_loader(abspath(join(base_path, "input.txt")))
    solve_puzzle(puzzle_input)

def convert_input_to_map(puzzle_input:str) -> list[list[bool]]:
    return [[char == "#" for char in puzzle_input_line] for puzzle_input_line in puzzle_input.splitlines()]

def solve_puzzle(puzzle_input: str) -> None:
    puzzle_map = convert_input_to_map(puzzle_input)
    part1_count = count_squares(puzzle_map, False)
    print(f"Part 1: {part1_count}")
    part2_count = count_squares(puzzle_map, True)
    print(f"Part 2: {part2_count}")

def get_all_squares(i: int, j: int, square_length: int, allow_rotation: bool) -> list[list[tuple[int,int]]]:
    """Get square rotation permutations"""
    result: list[list[tuple[int,int]]] = []
    n = 1 if not allow_rotation else square_length - 1
    for tilt in range(n):
        result.append([
            (i, j + tilt),
            (i + tilt, j + (square_length - 1)),
            (i + (square_length - 1) - tilt, j),
            (i + (square_length - 1), j + (square_length - 1) - tilt)
        ])
    return result

def is_out_of_bound(square: list[tuple[int,int]], max_i: int, max_j: int) -> bool:
    """ Check if corner of square is outside of the puzzle map"""
    for corner in square:
        if not (0 <= corner[0] < max_i and 0 <= corner[1] < max_j):
            return True
    return False

def filter_out_of_bound_squares(square_list: list[list[tuple[int,int]]], max_i: int, max_j: int) -> list[list[tuple[int,int]]]:
    return [square for square in square_list if not is_out_of_bound(square, max_i, max_j)]

def has_trees_at_all_corners(square: list[tuple[int,int]], puzzle_map: list[list[bool]]) -> bool:
    return reduce(lambda result, corner: result and puzzle_map[corner[0]][corner[1]], square, True)

def count_squares(puzzle_map: list[list[bool]], allow_rotation: bool) -> int:
    result = 0
    max_i = len(puzzle_map[0])
    max_j = len(puzzle_map)
    max_square_length = min(max_i, max_j)
    min_square_length = 2
    for square_length in range(min_square_length, max_square_length + 1):
        for i in range(len(puzzle_map) - (square_length - 1)):
            for j in range(len(puzzle_map[i]) - (square_length - 1)):
                square_list = get_all_squares(i, j, square_length, allow_rotation)
                valid_square_list = filter_out_of_bound_squares(square_list, max_i, max_j)
                for square in valid_square_list:
                    if has_trees_at_all_corners(square, puzzle_map):
                        result += 1
    return result

if __name__ == "__main__":
    main()
