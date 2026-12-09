import argparse
from datetime import date
import sys
sys.path.append('..')
from aoc_utils import get_input, submit_answer


def part_1(puzzle_input):
    tree_char = "#"
    tree_map = []
    # creating a dictionary with keys as (x, y) and values as char in location
    for y, row in enumerate(puzzle_input.split('\n'), 0):
        for x, char in enumerate(row, 0):
            if char == tree_char:
                tree_map.append((x, y))
    total = 0
    for x, y in tree_map:
        for dist in range(1, len(row)):
            tree_squares = [
                (x, y),
                (x + dist, y),
                (x, y + dist),
                (x + dist, y + dist)
            ]
            tree_squares = [x for x in tree_squares if x in tree_map]
            if len(tree_squares) == 4:
                total += 1
    return total


def part_2(puzzle_input):
    tree_char = "#"
    tree_map = []
    # creating a dictionary with keys as (x, y) and values as char in location
    for y, row in enumerate(puzzle_input.split('\n'), 0):
        for x, char in enumerate(row, 0):
            if char == tree_char:
                tree_map.append((x, y))
    total = 0
    for x, y in tree_map:
        for dist in range(1, len(row)):
            for offset in range(dist):
                tree_squares = [
                    (x, y),
                    (x + dist - offset, y + offset),
                    (x + offset, y + dist - offset),
                    (x + dist + offset, y + dist - offset)
                ]
            tree_squares = [x for x in tree_squares if x in tree_map]
            if len(tree_squares) == 4:
                total += 1
    return total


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