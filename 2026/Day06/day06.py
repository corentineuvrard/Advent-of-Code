import re
from collections import defaultdict
from math import sqrt

TARGET = '2026'
LIGHT_POSITIONS = [(47, 30), (29, 59), (56, 35)]
EXAMPLE_TARGET = '7'
EXAMPLE_LIGHT_POSITIONS = [(11, 20), (10, 22), (12, 20)]
KNOWN_LIGHTS = {'1', '2', '3'}


def parse_input(input_file: str) -> dict[str, set[str]]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: Undirected graph mapping each light to the lights it is connected to.
    """
    graph = defaultdict(set)
    with open(input_file, 'r') as f:
        for line in f:
            if not line.strip():
                continue
            lights = re.split(r'[-,]', line.strip())
            for i in range(1, len(lights)):
                graph[lights[0]].add(lights[i])
                graph[lights[i]].add(lights[0])
    return graph


def get_corners(graph: dict[str, set[str]]) -> list[str]:
    """
    Get the corners of the grid, the only lights with two connections.
    :param graph: Undirected graph of the lights.
    :return: The four corner lights.
    """
    corners = []
    for light in graph:
        if len(graph[light]) == 2:
            corners.append(light)
        if len(corners) == 4:
            break
    return corners


def get_opposite_diagonal(graph: dict[str, set[str]], start: str, depth: int) -> tuple[set[str], set[str]]:
    """
    Breadth-first search from a corner, stopped at a given depth.
    :param graph: Undirected graph of the lights.
    :param start: Corner to start from.
    :param depth: Depth at which to stop.
    :return: Lights at distance depth (the opposite diagonal), and lights at distance depth - 1.
    """
    diagonal = set()
    diagonal_neighbors = set()
    visited = {start}
    queue = [(start, 0)]

    for light, d in queue:
        if d == depth:
            diagonal.add(light)
        else:
            for neighbor in graph[light]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, d + 1))
                    if d + 2 == depth:
                        diagonal_neighbors.add(neighbor)

    return diagonal, diagonal_neighbors


def find_center(graph: dict[str, set[str]], start: str, lights: set[str], depth: int) -> str:
    """
    Breadth-first search from a corner, restricted to a set of lights.
    :param graph: Undirected graph of the lights.
    :param start: Corner to start from.
    :param lights: Lights the search may go through.
    :param depth: Distance of the light to find.
    :return: First light found at distance depth.
    """
    visited = {start}
    queue = [(start, 0)]

    for light, d in queue:
        if d == depth:
            return light
        for neighbor in graph[light]:
            if neighbor not in visited and neighbor in lights:
                visited.add(neighbor)
                queue.append((neighbor, d + 1))
    raise ValueError(f'No light found at distance {depth}')


def get_distances_to_lights(graph: dict[str, set[str]], start: str) -> list[int]:
    """
    Breadth-first search from a light until lights 1, 2 and 3 are found.
    :param graph: Undirected graph of the lights.
    :param start: Light to start from.
    :return: Distances from the start to lights 1, 2 and 3.
    """
    targets = [-1, -1, -1]
    visited = {start}
    queue = [(start, 0)]

    for light, d in queue:
        if light in KNOWN_LIGHTS:
            targets[int(light) - 1] = d
            if -1 not in targets:
                break
        for neighbor in graph[light]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, d + 1))

    return targets


def part1(graph: dict[str, set[str]]) -> str:
    """
    Solve part 1.
    :param graph: Undirected graph of the lights.
    :return: ID of the light exactly in the middle of the grid.
    """
    edge_length = int(sqrt(len(graph))) - 1
    corners = get_corners(graph)
    diagonal, diagonal_neighbors = get_opposite_diagonal(graph, corners[0], edge_length)
    next_corner = corners[1] if corners[1] in diagonal else corners[2]
    center = find_center(graph, next_corner, diagonal.union(diagonal_neighbors), edge_length)
    return center


def part2(graph: dict[str, set[str]], target: str, light_positions: list[tuple[int, int]]) -> str:
    """
    Solve part 2.
    :param graph: Undirected graph of the lights.
    :param target: Light to locate.
    :param light_positions: Positions of lights 1, 2 and 3.
    :return: Position of the target light, formatted as "r,c".
    """
    dists = get_distances_to_lights(graph, target)
    coordinates = [set(), set(), set()]

    for i in range(3):
        d = dists[i]
        r, c = light_positions[i]
        # Walk the Manhattan diamond of radius d in a single loop:
        # c follows the same pattern as r, d steps ahead (wrapped with the modulo).
        for k in range(4 * d):
            dr = abs(k - 2 * d) - d
            dc = abs((k + d) % (4 * d) - 2 * d) - d
            coordinates[i].add((r + dr, c + dc))

    target_coordinates = set.intersection(*coordinates)

    r, c = target_coordinates.pop()
    return f'{r},{c}'


def solve() -> None:
    """
    Solve the puzzle.
    """
    graph = parse_input('input.txt')
    print(part1(graph))
    print(part2(graph, EXAMPLE_TARGET, EXAMPLE_LIGHT_POSITIONS))


if __name__ == '__main__':
    solve()
