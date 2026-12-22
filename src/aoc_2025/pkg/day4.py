from typing import List


def import_puzzle_data(data_path: str) -> List[List[str]]:
    with open(data_path) as f:
        return [line.strip() for line in f.readlines()]


def part_one(puzzle_input) -> int:
    print(puzzle_input)

    for row in range(0, len(puzzle_input) - 1):
        for column in range(0, len(row) - 1):
            if (
                (row == 0 and column == 0)
                or (row == 0 and column == len(row) - 1)
                or (row == len(puzzle_input) - 1 and column == 0)
                or (row == len(puzzle_input) - 1 and column == len(row) - 1)
            ):
                continue

            if 

    return 0


def part_two(puzzle_input) -> int:
    return 0
