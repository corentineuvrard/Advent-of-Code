TREE = '#'


def parse_input(input_file: str) -> list[str]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: Map of the trees, one string per row.
    """
    with open(input_file, 'r') as f:
        return [line.strip() for line in f if line.strip()]


def part1(tree_map: list[str]) -> int:
    """
    Solve part 1.
    :param tree_map: Map of the trees.
    :return: Number of grid-aligned squares whose four corners are trees.
    """
    height, width = len(tree_map), len(tree_map[0])
    square_count = 0

    for row in range(height - 1):
        for col in range(width - 1):
            if tree_map[row][col] != TREE:
                continue
            for next_col in range(col + 1, col + min(height - row, width - col)):
                next_row = row + next_col - col
                if (tree_map[row][next_col] == TREE
                        and tree_map[next_row][next_col] == TREE
                        and tree_map[next_row][col] == TREE):
                    square_count += 1
    return square_count


def part2(tree_map: list[str]) -> int:
    """
    Solve part 2.
    Each square is found from the single corner whose next side goes (row_step >= 0, col_step >= 1),
    so it is counted exactly once.
    :param tree_map: Map of the trees.
    :return: Number of squares at any rotation whose four corners are trees.
    """
    height, width = len(tree_map), len(tree_map[0])
    square_count = 0

    for row in range(height - 1):
        for col in range(width - 1):
            if tree_map[row][col] != TREE:
                continue
            for row_step in range(min(height - row, col + 1)):
                for col_step in range(1, min(width - col, height - (row + row_step))):
                    if (tree_map[row + row_step][col + col_step] == TREE
                            and tree_map[row + row_step + col_step][col + col_step - row_step] == TREE
                            and tree_map[row + col_step][col - row_step] == TREE):
                        square_count += 1
    return square_count


def solve() -> None:
    """
    Solve the puzzle
    """
    tree_map = parse_input('input.txt')
    print(part1(tree_map))
    print(part2(tree_map))


if __name__ == '__main__':
    solve()
