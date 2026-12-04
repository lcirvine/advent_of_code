import argparse
from datetime import date
import sys
sys.path.append('..')
from aoc_utils import get_input, submit_answer


def part_1(puzzle_input):
    tree_map = []
    # creating a dictionary with keys as (x, y) and values as char in location
    for y, row in enumerate(puzzle_input.split('\n'), 0):
        for x, char in enumerate(row, 0):
            if char == "#":
                tree_map.append((x, y))
    all_squares = []
    for x, y in tree_map:
        for nx, ny in tree_map:
            side_len = abs(nx - x)
            if side_len > 0:
                square_trees = [(x, y), (x + side_len, y), (x, y + side_len), (x + side_len, y + side_len)]
                square_trees = list(filter(lambda x: x in tree_map, square_trees))
                if len(square_trees) == 4 and square_trees not in all_squares:
                    all_squares.append(square_trees)
    return len(all_squares)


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