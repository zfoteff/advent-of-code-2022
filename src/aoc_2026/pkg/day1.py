from collections import defaultdict
from typing import List
from math import prod


def import_puzzle_data(data_path: str) -> List[int]:
    with open(data_path) as f:
        return [int(datum.strip()) for datum in f.readlines()]


def part_one(puzzle_data: List[int]) -> int:
    result = defaultdict(int)
    for datum in puzzle_data:
        result[datum] += 1
    return prod(
        list(
            dict(sorted(result.items(), key=lambda item: item[1], reverse=True)).keys()
        )[0:3]
    )


def part_two(puzzle_data: List[int]) -> int:
    result = defaultdict(int)
    for datum in puzzle_data:
        result[datum] += 1
    return prod(
        list(
            dict(sorted(result.items(), key=lambda item: item[1])).keys()
        )[0:3]
    )
