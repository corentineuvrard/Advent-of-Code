ILLEGIBLE = '?'


def parse_input(input_file: str) -> list[str]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: Barcodes of the list.
    """
    with open(input_file, 'r') as f:
        return [line.strip() for line in f if line.strip()]


def get_min_instructions(barcode: str) -> int:
    """
    Get the fewest number of instructions required to reprint a barcode.
    :param barcode: Barcode to reprint.
    :return: Length of the shortest instruction sequence.
    """
    color_positions = {}
    for position, color in enumerate(barcode):
        if color != ILLEGIBLE:
            color_positions.setdefault(color, []).append(position)

    if not color_positions:
        return 1

    known_positions = [position for positions in color_positions.values() for position in positions]
    for instruction_count in range(len(color_positions), len(barcode)):
        for start_position in known_positions:
            next_position = start_position + instruction_count
            while next_position < len(barcode):
                if barcode[next_position] not in (barcode[start_position], ILLEGIBLE):
                    # Conflict: another color every instruction_count steps.
                    break
                next_position += instruction_count
            else:
                # The while ended without a break: no conflict from this position,
                # so continue with the next start position.
                continue
            # Reached only after the while's break: this instruction count fails,
            # so stop checking positions and try the next count.
            break
        else:
            # The for ended without a break: no position had a conflict,
            # so this is the fewest number of instructions.
            return instruction_count

    # Printing the whole barcode as instructions always works.
    return len(barcode)


def part1(barcodes: list[str]) -> int:
    """
    Solve part 1.
    :param barcodes: Barcodes of the list.
    :return: Total number of instructions required to reprint every barcode.
    """
    return sum(get_min_instructions(barcode) for barcode in barcodes)


def part2(barcodes: list[str]) -> int:
    """
    Solve part 2.
    :param barcodes: Barcodes of the list.
    :return: Number of instructions required to reprint the single giant barcode.
    """
    return get_min_instructions(''.join(barcodes))


def solve() -> None:
    """
    Solve the puzzle
    """
    barcodes = parse_input('input.txt')
    print(part1(barcodes))
    print(part2(barcodes))


if __name__ == '__main__':
    solve()
