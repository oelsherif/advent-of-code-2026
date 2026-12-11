import time, math
t0 = time.perf_counter()

with open("inputs/input10.txt", "r") as File:
    lines = File.read().splitlines()

blank_idxs = [-1] + [idx for idx, line in enumerate(lines) if line == ''] + [len(lines)]
grids = []
for i in range(len(blank_idxs[:-1])):
    a, b = blank_idxs[i]+1, blank_idxs[i+1]
    grids.append(lines[a:b])

deltas = [(0, -1), (0, 1), (1, 0), (-1, 0)]

def printGrid(grid):
    for row in grid:
        print(row)

def findThing(grid, thing):
    locs = []
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char == thing:
                locs.append((x,y))
    return locs

def findPathLen(grid, start):
    '''find path length from start to end for one robot'''
    current, visited = {start}, {start}
    step = 0
    while current:
        step += 1
        new = set()
        for x0, y0 in current:
            for dx, dy in deltas:
                x, y = x0+dx, y0+dy
                char = grid[y][x]
                if char == 'S':
                    return step
                if char == '.':
                    new.add((x,y))
        current = new.copy() - visited
        visited |= new


def minInstructions(grid):
    '''find minimum number of instructions to get robots to shelters'''
    robot_locs = findThing(grid, '@')
    path_lens = []
    for robot_loc in robot_locs:
        path_lens.append(findPathLen(grid, robot_loc))
    return sum(path_lens)

# def findAllPathLen(grid):
#     '''find the length of path when instructions are to all robots simultaneously'''
#     robot_locs = tuple(findThing(grid, '@'))
#     shelter_locs = tuple(findThing(grid, 'S'))
#     current, visited = {robot_locs}, {robot_locs}
#     step = 0
#     while current:
#         step += 1
#         new = set()
#         for old_locs in current:
#             for dx, dy in deltas:
#                 arr = []
#                 for x0, y0 in old_locs:
#                     x, y = x0+dx, y0+dy
#                     if grid[y][x] == '#':
#                         arr.append((x0, y0))
#                     else:
#                         arr.append((x, y))
#                 else:
#                     new.add(tuple(arr))
#         if shelter_locs in new:
#             print(step)
#             return step
#         current = new.copy() - visited
#         visited |= new

mins_p1 = [minInstructions(grid) for grid in grids]
ans_p1 = math.prod(mins_p1)
# mins_p2 = [findAllPathLen(grid) for grid in grids]
# ans_p2 = math.prod(mins_p2)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
