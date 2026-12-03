import time, collections
t0 = time.perf_counter()

with open("inputs/input03.txt", "r") as File:
    grid = File.read().splitlines() 

n_rows, n_cols = len(grid), len(grid[0])

ans_p1 = 0
for y1, row in enumerate(grid):
    for x1, char1 in enumerate(row):
        if char1 == '.':
            continue
        for x2 in range(x1+1, n_cols):
            if row[x2] == '.':
                continue
            y2 = y1 + (x2 - x1)
            if y2 >= n_rows:
                continue
            if grid[y2][x1] == '#' and grid[y2][x2] == '#':
                ans_p1 += 1

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :.2f}ms")


