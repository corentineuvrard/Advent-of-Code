from collections import Counter
import heapq
import math


def parse_input(input_file: str) -> list[int]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: ID number of each container.
    """
    with open(input_file, 'r') as f:
        return [int(line) for line in f if line.strip()]


def part1(container_ids: list[int]) -> int:
    """
    Solve part 1.
    :param container_ids: ID number of each container.
    :return: Product of the three IDs which appear most often.
    """
    id_counts = Counter(container_ids)
    most_common_ids = [container_id for container_id, _ in id_counts.most_common(3)]
    return math.prod(most_common_ids)


def part2(container_ids: list[int]) -> int:
    """
    Solve part 2.
    :param container_ids: ID number of each container.
    :return: Product of the three IDs which appear least often.
    """
    id_counts = Counter(container_ids)
    least_common_ids = heapq.nsmallest(3, id_counts, key=lambda container_id: id_counts[container_id])
    return math.prod(least_common_ids)


def solve() -> None:
    """
    Solve the puzzle
    """
    container_ids = parse_input('input.txt')
    print(part1(container_ids))
    print(part2(container_ids))


if __name__ == '__main__':
    solve()
