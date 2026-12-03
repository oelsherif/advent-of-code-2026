import time
t0 = time.perf_counter()

with open("inputs/input03.txt", "r") as File:
    grid = File.read().splitlines() 

n_rows, n_cols = len(grid), len(grid[0])
tree_locs = []
for y, row in enumerate(grid):
    for x, char in enumerate(row):
        if char == '#':
            tree_locs.append((x, y))
tree_locs_set = set(tree_locs)

def find_corners(pos1, pos3):
    '''return two remaining square vertices given two opposite vertices'''
    (x1, y1), (x3, y3) = pos1, pos3
    x_mid, y_mid = (x1+x3)/2, (y1+y3)/2
    x_diff, y_diff = x3 - x_mid, y3 - y_mid
    rev_x_diff, rev_y_diff = y_diff, x_diff
    x2, y2 = x_mid + rev_x_diff, y_mid - rev_y_diff
    x4, y4 = x_mid - rev_x_diff, y_mid + rev_y_diff
    return (x2, y2), (x4, y4)

ans_p1, ans_p2 = 0, 0 #this method will double count
for i, (x1, y1) in enumerate(tree_locs):
    for x3, y3 in tree_locs[i+1:]:
        #y3 guaranteed to be >= y1
        if x3 <= x1:
            continue
        pos2, pos4 = find_corners((x1, y1), (x3, y3))
        if pos2 in tree_locs_set and pos4 in tree_locs_set:
            ans_p2 += 1
            if abs(x3-x1) == abs(y3-y1):
                ans_p1 += 1

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
