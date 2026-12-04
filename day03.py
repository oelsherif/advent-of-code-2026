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

ans_p1, ans_p2 = 0, 0 
for i, (x1, y1) in enumerate(tree_locs):
    for x2, y2 in tree_locs[i+1:]:
        #y2 guaranteed to be >= y1
        if x2 <= x1:
            continue
        dx, dy = x2 - x1, y2 - y1
        pos3 = (x2 - dy, y2 + dx)
        pos4 = (x1 - dy, y1 + dx)
        if pos3 in tree_locs_set and pos4 in tree_locs_set:
            ans_p2 += 1
            if y1 == y2:
                ans_p1 += 1

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
