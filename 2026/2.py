# https://adventofcode.com/2023
import pathlib
import sys

filepath = pathlib.Path(__file__)
sys.path.append(str(filepath.parent.parent))
from helpers import *

filepath = pathlib.Path(__file__)
data_file = filepath.parent.joinpath(filepath.stem + ".dat")

thing = "roygbv"

with open(data_file) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        order = list(line)
        break

avail = {}
for o in order:
    print(o)
    if o not in avail:
        avail[o] = 0
    avail[o] += 1


def next_guy(x):
    return (x + 1) % len(thing)


def calc(curr, to_try):
    dist = 0
    curr = next_guy(curr)
    dist += 1
    while thing[curr] != to_try:
        curr = next_guy(curr)
        dist += 1
    return dist, curr


dist = 0
curr = 0
while any(map(lambda x: x[1] != 0, avail.items())):
    print(avail)
    tracker = {}
    for to_try, left in avail.items():
        if left != 0:
            tracker[to_try] = calc(curr, to_try)
    print(tracker)
    new = sorted([(value, key) for key, value in tracker.items()])
    dist += new[-1][0][0]
    avail[new[-1][1]] -= 1
    print("letter", new[-1][1])
    curr = new[-1][0][1]
print(dist)


# part 1
# # https://adventofcode.com/2023
# import pathlib
# import sys

# filepath = pathlib.Path(__file__)
# sys.path.append(str(filepath.parent.parent))
# from helpers import *

# filepath = pathlib.Path(__file__)
# data_file = filepath.parent.joinpath(filepath.stem + ".dat")

# thing = "roygbv"

# with open(data_file) as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         order = list(line)
#         break


# def next_guy(x):
#     return (x + 1) % len(thing)


# dist = 0
# curr = 0
# for n in order:
#     curr = next_guy(curr)
#     dist += 1
#     while thing[curr] != n:
#         curr = next_guy(curr)
#         dist += 1
# print(dist)
