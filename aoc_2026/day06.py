import argparse
import sys
from collections import defaultdict
from datetime import date

sys.path.append('..')
from aoc_utils import get_input, submit_answer


def part_1(puzzle_input):
    connected_lights = defaultdict(set)
    for connection in puzzle_input:
        a, b = connection.split("-")
        for bb in b.split(","):
            connected_lights[int(a)].add(int(bb))
            connected_lights[int(bb)].add(int(a))
    # sorting connected lights by lights with the most connections
    connected_lights = dict(sorted(connected_lights.items(), key=lambda x: len(x[1]), reverse=True))
    return next(iter(connected_lights))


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

    puzzle_input = get_input(day_num=args.day_num, test=args.test).split(args.sep)

    a1 = part_1(puzzle_input)
    a2 = part_2(puzzle_input)
    submit_answer(answer_1=a1, answer_2=a2, day_num=args.day_num, submit=args.submit)