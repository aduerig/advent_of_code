# https://adventofcode.com/2023
import pathlib
import sys

filepath = pathlib.Path(__file__)
sys.path.append(str(filepath.parent.parent))
from helpers import *

filepath = pathlib.Path(__file__)
data_file = filepath.parent.joinpath(filepath.stem + ".dat")

lol = {}
with open(data_file) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        if int(line) not in lol:
            lol[int(line)] = 0
        lol[int(line)] += 1

new = sorted([(value, key) for key, value in lol.items()])
print(new[0][1] * new[1][1] * new[2][1])


# part 1
# # https://adventofcode.com/2023
# import pathlib
# import sys

# filepath = pathlib.Path(__file__)
# sys.path.append(str(filepath.parent.parent))
# from helpers import *

# filepath = pathlib.Path(__file__)
# data_file = filepath.parent.joinpath(filepath.stem + ".dat")

# lol = {}
# with open(data_file) as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         if int(line) not in lol:
#             lol[int(line)] = 0
#         lol[int(line)] += 1

# new = sorted([(value, key) for key, value in lol.items()], reverse=True)
# print(new[0][1] * new[1][1] * new[2][1])
