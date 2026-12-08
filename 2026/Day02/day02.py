from collections import Counter

WAYPOINT_COLORS = 'roygbv'
PATTERN_LENGTH = len(WAYPOINT_COLORS)
COLOR_POSITIONS = {color: position for position, color in enumerate(WAYPOINT_COLORS)}
START_COLOR = 'r'


def parse_input(input_file: str) -> list[str]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: Program of the robot, as a list of waypoint colors.
    """
    with open(input_file, 'r') as f:
        return list(f.readline().strip())


def get_distance(current_color: str, next_color: str) -> int:
    """
    Get the distance from a waypoint to the very next waypoint of a given color.
    :param current_color: Color of the waypoint the robot is at.
    :param next_color: Color of the waypoint to go to.
    :return: Distance traveled by the robot.
    """
    distance = COLOR_POSITIONS[next_color] - COLOR_POSITIONS[current_color]
    return distance if distance > 0 else distance + PATTERN_LENGTH


def part1(program: list[str]) -> int:
    """
    Solve part 1.
    :param program: Program of the robot.
    :return: Total distance traveled by the robot.
    """
    total_distance = 0
    current_color = START_COLOR
    for next_color in program:
        total_distance += get_distance(current_color, next_color)
        current_color = next_color
    return total_distance


def part2(program: list[str]) -> int:
    """
    Solve part 2.
    :param program: Program of the robot.
    :return: Total distance traveled by the robot once the program is rearranged.
    """
    color_counts = Counter(program)
    # The furthest move is always to the same color, then to the color just behind it in the pattern.
    furthest_first_order = START_COLOR + WAYPOINT_COLORS[::-1].replace(START_COLOR, '')

    total_distance = 0
    current_color = START_COLOR
    for next_color in furthest_first_order:
        if color_counts[next_color] > 0:
            total_distance += get_distance(current_color, next_color) + (color_counts[next_color] - 1) * PATTERN_LENGTH
            current_color = next_color
    return total_distance


def solve() -> None:
    """
    Solve the puzzle
    """
    program = parse_input('input.txt')
    print(part1(program))
    print(part2(program))


if __name__ == '__main__':
    solve()
