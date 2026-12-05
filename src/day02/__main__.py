from collections import deque
from os.path import abspath, dirname, join
from typing import TypedDict

from src.utils import puzzle_input_loader


class ProgramInstruction(TypedDict):
    counter: int

def main() -> None:
    """ https://adventofcode.com/2026/day/2 """
    print("Advent of Code 2026 - Day 02")
    base_path = dirname(__file__)
    # Loads the puzzle input located in the day's folder
    puzzle_input = puzzle_input_loader(abspath(join(base_path, "input.txt")))
    solve_puzzle(puzzle_input)

def solve_puzzle(program: str) -> None:
    distance = calculate_distance(program)
    print(f"Part 1: {distance}")
    optimized_program = optimize_program(program)
    optimized_distance = calculate_distance(optimized_program)
    print(f"Part 2: {optimized_distance}")

def calculate_distance(program: str, waypoint_pattern: str = "roygbv") -> int:
    total_distance = 0
    current_pattern_index = 0

    for prog_instruction in program:
        next_pattern_index = waypoint_pattern.index(prog_instruction)
        if current_pattern_index < next_pattern_index:
            distance = next_pattern_index - current_pattern_index
        else:
            distance = len(waypoint_pattern) - current_pattern_index + next_pattern_index
        total_distance += distance
        current_pattern_index = next_pattern_index
    
    return total_distance

def optimize_program(program: str, waypoint_pattern: str = "roygbv") -> str:
    # Index program instructions and count occurences
    prog_instruction_dict: dict[str, ProgramInstruction] = {}
    for prog_instruction in program:
        item = prog_instruction_dict.get(prog_instruction)
        if item is not None:
            item["counter"] += 1
        else:
            prog_instruction_dict[prog_instruction] = {"counter": 1}

    optimized_program = ""

    # Re-arrange waypoints in descending distance order to easily traverse them
    desc_waypoints_pattern = deque(waypoint_pattern)
    desc_waypoints_pattern.reverse()
    desc_waypoints_pattern.rotate(1)

    for waypoint in desc_waypoints_pattern:
        item = prog_instruction_dict.get(waypoint)
        if item != None:
            # Add the number of characters found to the optimized program
            optimized_program += "".join([waypoint for __i in range(item["counter"])])

    return optimized_program

if __name__ == "__main__":
    main()
