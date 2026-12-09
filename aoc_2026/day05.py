import argparse
import itertools
import sys
from datetime import date

sys.path.append('..')
from aoc_utils import get_input, submit_answer


def get_buttons(puzzle_input: str) -> list:
    return puzzle_input.lstrip("[").rstrip("]").split("] [")

def button_instructions(start_num: int, instruction: str) -> int:
    # [A] 
    if instruction.isdigit():
        if start_num == 0:
            num = int(instruction)
        else: 
            num = int(str(start_num) + instruction)
    # [*A]
    if instruction.startswith("*"):
        num = start_num * int(instruction.removeprefix("*"))
    # [/A]
    if instruction.startswith("/"):
        num = start_num // int(instruction.removeprefix("/"))
    # [A->B]
    if "->" in instruction:
        a, b = instruction.split("->")
        num = int(str(start_num).replace(a, b))
    # [oct]
    if instruction == "oct":
        num = int(oct(start_num).removeprefix("0o"))
    # [bksp]
    if instruction == "bksp":
        if len(str(start_num)) == 1:
            num = 0
        else:
            num = int(str(start_num)[:-1])
    if len(str(num)) > 4:
        return start_num
    else:
        return num

def press_buttons(instructions: tuple[str]) -> int:
    num = 0
    for instr in instructions:
        num = button_instructions(num, instr)
    return num

def part_1(puzzle_input):
    reachable_numbers = {0}
    buttons = get_buttons(puzzle_input)
    for i in range(4):
        for subset in itertools.product(buttons, repeat=i):
            reachable_numbers.add(press_buttons(subset))
    return sum(reachable_numbers)


def part_2(puzzle_input):
        reachable_numbers = {0}
        buttons = get_buttons(puzzle_input)
        for i in range(4):
            for subset in itertools.product(buttons, repeat=i):
                reachable_numbers.add(press_buttons(subset))
        return sum(reachable_numbers)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Advent of Code solution')
    parser.add_argument('-t', '--test', action='store_true', help='Use test input')
    parser.add_argument('-d', '--day_num', type=int, help='Day number for Advent of Code')
    parser.add_argument('-p', '--sep', type=str, default='\n', help='Input separator')
    parser.add_argument('-s', '--submit', action='store_true', help='Submit the answer to Advent of Code')
    args = parser.parse_args()
    if not args.day_num:
        args.day_num = date.today().day

    puzzle_input = get_input(day_num=args.day_num, test=args.test)

    a1 = part_1(puzzle_input)
    a2 = part_2(puzzle_input)
    submit_answer(answer_1=a1, answer_2=a2, day_num=args.day_num, submit=args.submit)