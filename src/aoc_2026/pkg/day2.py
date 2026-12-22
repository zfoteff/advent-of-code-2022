from collections import List
from enum import Enum

def import_puzzle_data(data_path: str) -> List[str]:
    with open(data_path) as f:
        return [(datum.strip()) for datum in f.readlines()]


def part_one(puzzle_data: List[int]) -> int:
   waypoints = ['r','o','y','g','b','v']
   steps = 0
   puzzle_iter = iter(puzzle_data)
   current_waypoint = next(puzzle_iter)
   next_waypoint = next(puzzle_iter)
   
   while puzzle_iter.
       
       

def part_two(puzzle_data: List[int]) -> int:
    return 0