# https://adventofcode.com/2023
import pathlib
import sys

filepath = pathlib.Path(__file__)
sys.path.append(str(filepath.parent.parent))
from helpers import *

filepath = pathlib.Path(__file__)
data_file = filepath.parent.joinpath(filepath.stem + ".dat")


the_map = []
with open(data_file) as f:
    for line in f:
        line = line.strip()
        the_map.append(list(line))


squares = 0
for y in range(len(the_map)):
    for x in range(len(the_map[y])):
        ele = the_map[y][x]

        for lower_y in range(y + 1, len(the_map)):
            result = True
            for nx, ny in [
                (x, y),
                (x, y + lower_y),
                (x + lower_y, y),
                (x + lower_y, y + lower_y),
            ]:
                if nx >= len(the_map[y]) or ny >= len(the_map):
                    result = False
                    continue

                result = result and bool(the_map[ny][nx] == "#")

            squares += int(result)

print(squares)

# too high
# 39756

# too low
# 115
