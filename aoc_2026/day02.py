import argparse
import sys
from collections import Counter, deque
from datetime import date

sys.path.append('..')
from aoc_utils import get_input, submit_answer

pattern = "roygbv"

def part_1(puzzle_input):
    total_dist = 0
    prev_point = "r"
    for waypoint in puzzle_input:
        dist = pattern.index(waypoint) - pattern.index(prev_point)
        if dist < 1:
            dist += 6
        total_dist += dist
        prev_point = waypoint
    return total_dist


def part_2(puzzle_input):
    c = Counter(puzzle_input)
    d = deque(pattern)
    d.reverse()
    r = d.pop()
    d.appendleft(r)
    # rvbgyo
    rearranged_input = ''.join([l * c[l] for l in d])
    return part_1(rearranged_input)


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