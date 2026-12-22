def import_puzzle_data(data_path: str) -> list[str]:
    with open(data_path) as f:
        return [(datum.strip()) for datum in f.read()]


def part_one(puzzle_data: list[int]) -> int:
    waypoints = ['r','o','y','g','b','v']
    steps = 0
    puzzle_iter = iter(puzzle_data)
    current_waypoint = "r"
    next_waypoint = next(puzzle_iter)
   
    while True:
        try:
            current_waypoint_idx = waypoints.index(current_waypoint)
            next_waypoint_idx = waypoints.index(next_waypoint)
            print(f"Current waypoint: {current_waypoint}:{current_waypoint_idx}\nNext waypoint: {next_waypoint}:{next_waypoint_idx}")

            if current_waypoint_idx == next_waypoint_idx:
                steps += len(waypoints)
            if current_waypoint_idx > next_waypoint_idx:
                steps += len(waypoints) - (current_waypoint_idx + 1) + (next_waypoint_idx + 1)
            else:
                steps += next_waypoint_idx - current_waypoint_idx

            print(f"Total Steps: {steps}")
            current_waypoint = next_waypoint
            next_waypoint = next(puzzle_iter)

        except StopIteration:
            break

    return steps
       

def part_two(puzzle_data: List[int]) -> int:
    return 0