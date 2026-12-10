from collections.abc import Callable
from functools import partial

PRESS_LIMIT = 3
DISPLAY_LIMIT = 9999


def append(value: int, digit: int) -> int:
    """
    Append a digit to the displayed value.
    :param value: Displayed value.
    :param digit: Digit to append.
    :return: New displayed value.
    """
    return value * 10 + digit


def multiply(value: int, factor: int) -> int:
    """
    Multiply the displayed value.
    :param value: Displayed value.
    :param factor: Factor to multiply by.
    :return: New displayed value.
    """
    return value * factor


def divide(value: int, divisor: int) -> int:
    """
    Divide the displayed value, rounded down.
    :param value: Displayed value.
    :param divisor: Divisor to divide by.
    :return: New displayed value.
    """
    return value // divisor


def replace(value: int, before: str, after: str) -> int:
    """
    Replace all instances of a digit in the displayed value.
    :param value: Displayed value.
    :param before: Digit to replace.
    :param after: Replacement digit.
    :return: New displayed value.
    """
    return int(str(value).replace(before, after))


def octal(value: int) -> int:
    """
    Replace the displayed value with the digits of its octal representation.
    :param value: Displayed value.
    :return: New displayed value.
    """
    return int(oct(value)[2:])


def backspace(value: int) -> int:
    """
    Remove the rightmost digit of the displayed value.
    :param value: Displayed value.
    :return: New displayed value.
    """
    return value // 10


def parse_input(input_file: str) -> list[Callable[[int], int]]:
    """
    Parse input.
    :param input_file: Input file to parse.
    :return: Buttons of the microwave, each taking and returning the displayed value.
    """
    with open(input_file, 'r') as f:
        labels = f.read().split()

    buttons = []
    for label in labels:
        content = label[1:-1]
        if content.isdigit():
            buttons.append(partial(append, digit=int(content)))
        elif content.startswith('*'):
            buttons.append(partial(multiply, factor=int(content[1:])))
        elif content.startswith('/'):
            buttons.append(partial(divide, divisor=int(content[1:])))
        elif '->' in content:
            before, after = content.split('->')
            buttons.append(partial(replace, before=before, after=after))
        elif content == 'oct':
            buttons.append(octal)
        elif content == 'bksp':
            buttons.append(backspace)
    return buttons


def part1(buttons: list[Callable[[int], int]]) -> int:
    """
    Solve part 1.
    :param buttons: Buttons of the microwave.
    :return: Sum of every number reachable in at most three button presses.
    """
    reachable_values = {0}
    for _ in range(PRESS_LIMIT):
        for value in list(reachable_values):
            for button in buttons:
                reachable_values.add(button(value))
    return sum(reachable_values)


def part2(buttons: list[Callable[[int], int]]) -> int:
    """
    Solve part 2.
    :param buttons: Buttons of the microwave.
    :return: Sum of every number reachable in any number of button presses.
    """
    reachable_values = {0}
    while True:
        frozen_values = list(reachable_values)
        for value in frozen_values:
            for button in buttons:
                new_value = button(value)
                # A button that would exceed four digits does nothing, so its result is dropped.
                if new_value <= DISPLAY_LIMIT:
                    reachable_values.add(new_value)
        # No new value this round: every reachable number has been found.
        if len(reachable_values) == len(frozen_values):
            break
    return sum(reachable_values)


def solve() -> None:
    """
    Solve the puzzle.
    """
    buttons = parse_input('input.txt')
    print(part1(buttons))
    print(part2(buttons))


if __name__ == '__main__':
    solve()
