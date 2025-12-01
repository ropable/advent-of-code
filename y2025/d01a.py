from pathlib import Path
from typing import List, Tuple


def get_puzzle_input() -> str:
    file_path = Path(Path(__file__).parent, "d01a_input.txt")
    with file_path.open("r") as puzzle_input:
        return puzzle_input.read()


def parse_input(input: str) -> List[Tuple]:
    input = input.splitlines()
    instructions = []
    # For each element in the input, parse the instruction.
    for el in input:
        direction, count = el[0], int(el[1:])
        instructions.append((direction, count))

    return instructions


def get_dial() -> List[int]:
    return [i for i in range(0, 100)]


def get_dial_state(instructions=[], dial=None):
    if not dial:
        dial = get_dial()

    count_zero = 0
    position = 50
    print(f"The dial starts by pointing at {dial[position]}.")

    for instruction in instructions:
        instruction = list(instruction)
        if instruction[1] > 100:
            instruction[1] = instruction[1] % 100
        elif instruction[1] < -100:
            instruction[1] = instruction[1] % -100

        if instruction[0] == "L":
            position -= instruction[1]
        else:
            position += instruction[1]

        # Account for the instructions "wrapping around" the 100 positions of the dial.
        if position > 100:
            position -= 100
        elif position < -100:
            position += 100
        elif position == 100:
            position = 0

        print(
            f"The dial is rotated {instruction[0]}{instruction[1]} to point at {dial[position]}."
        )
        if position in [
            0,
            -100,
        ]:  # In the dial array, `0` and `-100` are the same element.
            count_zero += 1

    print(f"The dial pointed at 0 a total of {count_zero} times.")


def test():
    test_data = """L68
    L30
    R48
    L5
    R60
    L55
    L1
    L99
    R14
    L82"""
    instructions = parse_input(test_data)
    get_dial_state(instructions)


def main():
    data = get_puzzle_input()
    instructions = parse_input(data)
    get_dial_state(instructions)


if __name__ == "__main__":
    main()
