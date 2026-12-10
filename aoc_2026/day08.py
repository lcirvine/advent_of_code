import argparse
import re
import sys
from datetime import date

sys.path.append('..')
from aoc_utils import get_input, submit_answer


def part_1(puzzle_input):
    s = re.search(r"Seed: (\w*)", puzzle_input).group(1)
    start = int(re.search(r"Password start: (\d*)", puzzle_input).group(1))
    length = int(re.search(r"Password length: (\d*)", puzzle_input).group(1))

    i = 0
    while len(s) < (start + length):
        new_s = s[i: i + i + 1][::-1]
        s += new_s
        i += 1
    return s[start - 1: start + length - 1]


def part_2(puzzle_input):
    return None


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