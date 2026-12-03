# https://adventofcode.com/2023
import sys
import pathlib
import time

filepath = pathlib.Path(__file__)
sys.path.append(str(filepath.parent.parent))
from helpers import * 

filepath = pathlib.Path(__file__)
data_file = filepath.parent.joinpath(filepath.stem + '.dat')


start_time = time.time()
points = []
min_y = 99999999999
min_x = 99999999999
with open(data_file) as f:
    for line in f.readlines():
        line = line.strip()

        points.append(list(map(int, line.split(','))))
        min_x = min(min_x, points[-1][0])
        min_y = min(min_y, points[-1][1])

for index in range(len(points)):
    points[index][0] -= min_x
    points[index][1] -= min_y

max_x = 0
max_y = 0
for p in points:
    max_x = max(max_x, p[0])
    max_y = max(max_y, p[1])


print('Making grid with size:', (max_x + 1), 'x', (max_y + 1))
grid = [[0 for _ in range(max_x + 1)] for _ in range(max_y + 1)]
print(f'Grid made: {time.time() - start_time:.6f} seconds')
for p in points:
    x = p[0]
    y = p[1]
    grid[y][x] = 1


print('Started visiting all nodes')
ok = 0
for y in range(len(grid)):
    print('ok')
    for x in range(len(grid[0])):
        ok += 1

end_time = time.time()
print(f"visiting all nodes and making grid: {end_time - start_time:.6f} seconds, num nodes: {ok}")







# aller = []
# for a in range(len(points)):
#     for b in range(a + 1, len(points)):
#         pa = points[a]
#         pb = points[b]

#         x_dist = abs(pa[0] - pb[0]) + 1
#         y_dist = abs(pa[1] - pb[1]) + 1
#         aller.append(x_dist * y_dist)

# print(max(aller))



# part 1
# # https://adventofcode.com/2023
# import sys
# import pathlib

# filepath = pathlib.Path(__file__)
# sys.path.append(str(filepath.parent.parent))
# from helpers import * 

# filepath = pathlib.Path(__file__)
# data_file = filepath.parent.joinpath(filepath.stem + '.dat')


# points = []
# with open(data_file) as f:
#     for line in f.readlines():
#         line = line.strip()
#         points.append(list(map(int, line.split(','))))

# aller = []
# for a in range(len(points)):
#     for b in range(a + 1, len(points)):
#         pa = points[a]
#         pb = points[b]

#         x_dist = abs(pa[0] - pb[0]) + 1
#         y_dist = abs(pa[1] - pb[1]) + 1
#         aller.append(x_dist * y_dist)

# print(max(aller))






# --- Day 9: Movie Theater ---

# You slide down the firepole in the corner of the playground and land in the North Pole base movie theater!

# The movie theater has a big tile floor with an interesting pattern. Elves here are redecorating the theater by switching out some of the square tiles in the big grid they form. Some of the tiles are red; the Elves would like to find the largest rectangle that uses red tiles for two of its opposite corners. They even have a list of where the red tiles are located in the grid (your puzzle input).

# For example:

# 7,1
# 11,1
# 11,7
# 9,7
# 9,5
# 2,5
# 2,3
# 7,3

# Showing red tiles as # and other tiles as ., the above arrangement of red tiles would look like this:

# ..............
# .......#...#..
# ..............
# ..#....#......
# ..............
# ..#......#....
# ..............
# .........#.#..
# ..............

# You can choose any two red tiles as the opposite corners of your rectangle; your goal is to find the largest rectangle possible.

# For example, you could make a rectangle (shown as O) with an area of 24 between 2,5 and 9,7:

# ..............
# .......#...#..
# ..............
# ..#....#......
# ..............
# ..OOOOOOOO....
# ..OOOOOOOO....
# ..OOOOOOOO.#..
# ..............

# Or, you could make a rectangle with area 35 between 7,1 and 11,7:

# ..............
# .......OOOOO..
# .......OOOOO..
# ..#....OOOOO..
# .......OOOOO..
# ..#....OOOOO..
# .......OOOOO..
# .......OOOOO..
# ..............

# You could even make a thin rectangle with an area of only 6 between 7,3 and 2,3:

# ..............
# .......#...#..
# ..............
# ..OOOOOO......
# ..............
# ..#......#....
# ..............
# .........#.#..
# ..............

# Ultimately, the largest rectangle you can make in this example has area 50. One way to do this is between 2,5 and 11,1:

# ..............
# ..OOOOOOOOOO..
# ..OOOOOOOOOO..
# ..OOOOOOOOOO..
# ..OOOOOOOOOO..
# ..OOOOOOOOOO..
# ..............
# .........#.#..
# ..............

# Using two red tiles as opposite corners, what is the largest area of any rectangle you can make?

# Your puzzle answer was 4781235324.

# The first half of this puzzle is complete! It provides one gold star: *
# --- Part Two ---

# The Elves just remembered: they can only switch out tiles that are red or green. So, your rectangle can only include red or green tiles.

# In your list, every red tile is connected to the red tile before and after it by a straight line of green tiles. The list wraps, so the first red tile is also connected to the last red tile. Tiles that are adjacent in your list will always be on either the same row or the same column.

# Using the same example as before, the tiles marked X would be green:

# ..............
# .......#XXX#..
# .......X...X..
# ..#XXXX#...X..
# ..X........X..
# ..#XXXXXX#.X..
# .........X.X..
# .........#X#..
# ..............

# In addition, all of the tiles inside this loop of red and green tiles are also green. So, in this example, these are the green tiles:

# ..............
# .......#XXX#..
# .......XXXXX..
# ..#XXXX#XXXX..
# ..XXXXXXXXXX..
# ..#XXXXXX#XX..
# .........XXX..
# .........#X#..
# ..............

# The remaining tiles are never red nor green.

# The rectangle you choose still must have red tiles in opposite corners, but any other tiles it includes must now be red or green. This significantly limits your options.

# For example, you could make a rectangle out of red and green tiles with an area of 15 between 7,3 and 11,1:

# ..............
# .......OOOOO..
# .......OOOOO..
# ..#XXXXOOOOO..
# ..XXXXXXXXXX..
# ..#XXXXXX#XX..
# .........XXX..
# .........#X#..
# ..............

# Or, you could make a thin rectangle with an area of 3 between 9,7 and 9,5:

# ..............
# .......#XXX#..
# .......XXXXX..
# ..#XXXX#XXXX..
# ..XXXXXXXXXX..
# ..#XXXXXXOXX..
# .........OXX..
# .........OX#..
# ..............

# The largest rectangle you can make in this example using only red and green tiles has area 24. One way to do this is between 9,5 and 2,3:

# ..............
# .......#XXX#..
# .......XXXXX..
# ..OOOOOOOOXX..
# ..OOOOOOOOXX..
# ..OOOOOOOOXX..
# .........XXX..
# .........#X#..
# ..............

# Using two red tiles as opposite corners, what is the largest area of any rectangle you can make using only red and green tiles?
