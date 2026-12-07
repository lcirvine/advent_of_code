import argparse
from datetime import date
import sys
sys.path.append('..')
from aoc_utils import get_input, submit_answer


def min_period(barcode: str) -> int:
    """Smallest period where every position class mod p holds at most one known color."""
    for p in range(1, len(barcode)):
        if all(len(set(barcode[k::p]) - {"?"}) in {0, 1} for k in range(p)):
            return p
    return len(barcode)


def part_1(puzzle_input):
    return sum(map(min_period, puzzle_input))


def part_2(puzzle_input):
    return min_period(puzzle_input)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Advent of Code solution')
    parser.add_argument('-t', '--test', action='store_true', help='Use test input')
    parser.add_argument('-d', '--day_num', type=int, help='Day number for Advent of Code')
    parser.add_argument('-p', '--sep', type=str, default='\n', help='Input separator')
    parser.add_argument('-s', '--submit', action='store_true', help='Submit the answer to Advent of Code')
    args = parser.parse_args()
    if not args.day_num:
        args.day_num = date.today().day

    puzzle_input = get_input(day_num=args.day_num, test=args.test).split(args.sep)

    a1 = part_1(puzzle_input)
    a2 = part_2("".join(puzzle_input))
    submit_answer(answer_1=a1, answer_2=a2, day_num=args.day_num, submit=args.submit)