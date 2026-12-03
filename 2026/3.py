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


for y in range(len(the_map)):
    for x in range(len(the_map[y])):
        ele = the_map[y][x]

        for lower_y in range(y, len(the_map)):
            pass
