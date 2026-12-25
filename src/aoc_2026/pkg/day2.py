from collections import defaultdict


def import_puzzle_data(data_path: str) -> list[str]:
    with open(data_path) as f:
        return [(datum.strip()) for datum in f.read()]


def walk_through_waypoints(
    puzzle_input: list[str],
    waypoints=["r", "o", "y", "g", "b", "v"],
    starting_waypoint: str = "r",
) -> int:
    steps = 0
    puzzle_iter = iter(puzzle_input)
    current_waypoint = starting_waypoint
    next_waypoint = next(puzzle_iter)

    while True:
        try:
            current_waypoint_idx = waypoints.index(current_waypoint)
            next_waypoint_idx = waypoints.index(next_waypoint)

            if current_waypoint_idx == next_waypoint_idx:
                steps += len(waypoints)
            else:
                steps += (
                    len(waypoints)
                    - (current_waypoint_idx + 1)
                    + (next_waypoint_idx + 1)
                    if current_waypoint_idx > next_waypoint_idx
                    else next_waypoint_idx - current_waypoint_idx
                )

            current_waypoint = next_waypoint
            next_waypoint = next(puzzle_iter)

        except StopIteration:
            break

    return steps


def part_one(puzzle_data: list[int]) -> int:
    return walk_through_waypoints(puzzle_data)


def part_two(puzzle_data: list[int]) -> int:
    result = defaultdict(int)
    for datum in puzzle_data:
        result[datum] += 1

    max_distance_sorted_waypoints = list(
        ("r" * result["r"])
        + ("v" * result["v"])
        + ("b" * result["b"])
        + ("g" * result["g"])
        + ("o" * result["o"])
    )

    return walk_through_waypoints(max_distance_sorted_waypoints)
