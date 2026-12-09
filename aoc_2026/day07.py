import argparse
import re
import sys
from datetime import date

sys.path.append('..')
from aoc_utils import get_input, submit_answer

pat_loc = r"(\w*)\sis\sat\s(\d*)\,(\d*)"
pat_diff = r"(\w*)\sis\s(\+\d*|-\d*),(\+\d*|-\d*)\sfrom\s(\w*)"
pat_between = r"(\w*)\sis\sbetween\s(\w*)\sand\s(\w*)"


def part_1(puzzle_input):
    shovel_map = {}
    for loc in re.findall(pat_loc, puzzle_input):
        shovel_map[loc[0]] = (int(loc[1]), int(loc[2]))
    
    ref_diff = re.findall(pat_diff, puzzle_input)  #  node, xdiff, ydiff, ref
    ref_between = re.findall(pat_between, puzzle_input)  #  node, n1, n2

    additions = 1
    while additions > 0:
        additions = 0

        for node, xdiff, ydiff, ref in ref_diff:
            if node not in shovel_map and ref in shovel_map:
                shovel_map[node] = (shovel_map[ref][0] + int(xdiff), shovel_map[ref][1] + int(ydiff))
                additions += 1

        for node, n1, n2 in ref_between:
            if node not in shovel_map and n1 in shovel_map and n2 in shovel_map:
                n1x, n1y = shovel_map[n1]
                n2x, n2y = shovel_map[n2]
                x = int((n1x + n2x) / 2)
                y = int((n1y + n2y) / 2)
                shovel_map[node] = (x, y)
                additions += 1

    shovel_x, shovel_y = shovel_map['SHOVEL']
    return f"{shovel_x},{shovel_y}"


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