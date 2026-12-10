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
    for node, x, y in re.findall(pat_loc, puzzle_input):
        shovel_map[node] = (int(x), int(y))

    ref_diff = re.findall(pat_diff, puzzle_input)  #  node, xdiff, ydiff, ref
    ref_between = re.findall(pat_between, puzzle_input)  #  mid, left, right

    line_count = len(puzzle_input.split("\n"))
    while len(shovel_map) < line_count:

        for node, xdiff, ydiff, ref in ref_diff:
            if node not in shovel_map and ref in shovel_map:
                rx = shovel_map[ref][0]
                ry = shovel_map[ref][1]
                shovel_map[node] = (rx + int(xdiff), ry + int(ydiff))
                ref_diff.remove((node, xdiff, ydiff, ref))
            if ref not in shovel_map and node in shovel_map:
                nx = shovel_map[node][0]
                ny = shovel_map[node][1]
                shovel_map[ref] = (nx + int(xdiff) * -1, ny + int(ydiff) * -1)
                ref_diff.remove((node, xdiff, ydiff, ref))

        for mid, left, right in ref_between:
            mx, my = shovel_map.get(mid, (None, None))
            lx, ly = shovel_map.get(left, (None, None))
            rx, ry = shovel_map.get(right, (None, None))
            if mid not in shovel_map and left in shovel_map and right in shovel_map:
                x = int((lx + rx) / 2)
                y = int((ly + ry) / 2)
                shovel_map[mid] = (x, y)
                ref_between.remove((mid, left, right))
            if left not in shovel_map and mid in shovel_map and right in shovel_map:
                x = int(mx - (rx - mx))
                y = int(my - (ry - my))
                shovel_map[left] = (x, y)
                ref_between.remove((mid, left, right))
            if right not in shovel_map and mid in shovel_map and left in shovel_map:
                x = int(mx + (mx - lx))
                y = int(my + (my - ly))
                shovel_map[right] = (x, y)
                ref_between.remove((mid, left, right))

        shovel_loc = shovel_map.get("SHOVEL")
        if shovel_loc:
            break
    return f"{shovel_loc[0]},{shovel_loc[1]}"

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