import time
t0 = time.perf_counter()

with open("inputs/input09.txt", "r") as File:
    lines = File.read().splitlines()
grid = [list(line) for line in lines]

n_rows, n_cols = len(grid), len(grid[0])

dirs = ['N', 'S', 'E', 'W']

delta_dir = {
    'N': (0, -1),
    'S': (0, 1),
    'E': (1, 0),
    'W': (-1, 0),
}

rev_dir = {
    'N': 'S',
    'S': 'N',
    'E': 'W',
    'W': 'E',
}

trace_dirs = {
    '|': {'N', 'S'},
    '-': {'E', 'W'},
    'F': {'S', 'E'},
    '7': {'S', 'W'},
    'L': {'N', 'E'},
    'J': {'N', 'W'},
}

trace_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0,
}

def printGrid(grid):
    for row in grid:
        print(''.join(row))

def inGrid(pos):
    '''says whether coordinates are in grid'''
    x, y = pos
    if x < 0 or x >= n_cols:
        return False
    if y < 0 or y >= n_rows:
        return False
    return True
    
def getTrace(open_conns):
    '''get possible trace based on neighboring traces'''
    ons, offs = set(), set()
    for dir, value in open_conns.items():
        if value == True:
            ons.add(dir)
        elif value == False:
            offs.add(rev_dir[dir])
    if len(ons) == 2:
        for trace, dirs in trace_dirs.items():
            if ons == dirs:
                return trace
    if len(offs) == 2:
        if offs == {'N', 'S'}:
            return '-'
        if offs == {'E', 'W'}:
            return '|'
        for trace, dirs in trace_dirs.items():
            if offs == dirs:
                return trace 
    return None
    
def getPrintTime(grid):
    '''evaluate the printing time for the grid'''
    print_time = 0
    for y, row in enumerate(grid):
        for x, trace in enumerate(row):
            pos_factor = (1 + y + 1000*x)
            print_time += trace_time[trace] * pos_factor
    return print_time

changed = True
while changed:
    changed = False
    for y0, row in enumerate(grid):
        for x0, trace1 in enumerate(row):
            if trace1 != '.':
                continue
            open_conns = {dir: None for dir in dirs}
            for dir in dirs:
                dx, dy = delta_dir[dir]
                x, y = x0 + dx, y0 + dy
                if not inGrid((x, y)):
                    open_conns[dir] = False
                    continue
                trace2 = grid[y][x]
                if trace2 == '.':
                    continue
                elif trace2 == '#':
                    open_conns[dir] = False
                    continue
                if rev_dir[dir] in trace_dirs[trace2]:
                    open_conns[dir] = True
                else:
                    open_conns[dir] = False
            new_trace = getTrace(open_conns)
            if new_trace:
                grid[y0][x0] = new_trace
                changed = True
                
ans_p1 = getPrintTime(grid)
#printGrid(grid)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
