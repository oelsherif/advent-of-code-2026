import time, collections, copy, math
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

def countDots(grid):
    dot_count = 0
    for row in grid:
        for char in row:
            if char == '.':
                dot_count += 1
    return dot_count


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

for _ in range(3):    #'''resolve dot clusters that cause immediate closed loops'''
    #finding dot clusters
    dot_clusters = []
    clusters = []
    big_visited = set()
    for y0, row in enumerate(grid):
        for x0, trace in enumerate(row):
            if trace != '.':
                continue
            if (x0, y0) in big_visited:
                continue
            current, visited = {(x0, y0)}, {(x0, y0)}
            cluster = [(x0, y0)]
            while current:
                new = set()
                for (x, y) in current:
                    for dir in dirs:
                        dx, dy = delta_dir[dir]
                        new_x, new_y = x + dx, y + dy
                        if not inGrid((new_x, new_y)):
                            continue
                        if grid[new_y][new_x] == '.':
                            new.add((new_x, new_y))
                current = new.copy() - visited
                visited |= new
                cluster += list(current)
            dot_clusters.append(visited)
            clusters.append(cluster)
            big_visited |= visited

    exit_cluster, exit_dir = {}, {}
    cluster_exits = collections.defaultdict(set)
    for idx, cluster in enumerate(clusters):
        for (x0, y0) in cluster:
            for dir in dirs:
                dx, dy = delta_dir[dir]
                x, y = x0 + dx, y0 + dy
                if not inGrid((x, y)):
                    continue
                char = grid[y][x]
                if char == '.' or char == '#':
                    continue
                if rev_dir[dir] in trace_dirs[char]:
                    exit_cluster[(x0, y0)] = idx
                    exit_dir[(x0, y0)] = dir
                    cluster_exits[idx].add((x0, y0))
    exits = set(exit_dir.keys())

    exit_conn = {}
    to_visit = exits.copy()
    while(to_visit):
        pos0 = to_visit.pop()
        current = pos0
        dir = exit_dir[current]
        while True:
            x0, y0 = current
            dx, dy = delta_dir[dir]
            new_x, new_y = x0+dx, y0+dy
            if (new_pos := (new_x, new_y)) in to_visit:
                to_visit.remove(new_pos)
                exit_conn[pos0] = new_pos
                exit_conn[new_pos] = pos0
                break
            rev = rev_dir[dir]
            current = (new_x, new_y)
            trace = grid[new_y][new_x]
            dir, = trace_dirs[trace] - {rev}

    cluster_options = []
    for i, cluster in enumerate(clusters):
        options = [{}]
        for (x0, y0) in cluster:
            new_options = []
            for option in options:
                for trace, t_dirs in trace_dirs.items():
                    for dir in dirs:
                        flow = True if dir in t_dirs else False
                        dx, dy = delta_dir[dir]
                        new_x, new_y = x0+dx, y0+dy
                        if not inGrid((new_x, new_y)) or grid[new_y][new_x] == '#':
                            rev_flow = False
                            if flow == rev_flow:
                                continue
                            else:
                                break
                        if grid[new_y][new_x] == '.':
                            char = option.get((new_x, new_y))
                            if not char:
                                continue
                        else:
                            char = grid[new_y][new_x]
                        rev_flow = True if rev_dir[dir] in trace_dirs[char] else False
                        if flow == rev_flow:
                            continue
                        else:
                            break
                    else:
                        new_option = option.copy()
                        new_option[(x0, y0)] = trace
                        new_options.append(new_option)
            options = copy.deepcopy(new_options)
        cluster_options.append(options)


    filtered_cluster_options = []
    cluster_internal_conns = []
    for idx, options in enumerate(cluster_options):
        new_options = []
        conn_options = []
        clus_exits = cluster_exits[idx]
        for option in options:
            to_visit = clus_exits.copy()
            conns = {}
            while to_visit:
                exit = to_visit.pop()
                current = exit
                trace = option[exit]
                dir, = trace_dirs[trace] - {exit_dir[exit]}
                while True:
                    x0, y0 = current
                    dx, dy = delta_dir[dir]
                    x, y = x0+dx, y0+dy
                    current = (x, y)
                    if current in to_visit:
                        break
                    trace = option[current]
                    dir, = trace_dirs[trace] - {rev_dir[dir]}
                if current == exit_conn[exit]:
                    break
                else:
                    conns[exit] = current
                    conns[current] = exit
                    to_visit.remove(current)
            else:
                new_options.append(option)
                conn_options.append(conns)
        filtered_cluster_options.append(new_options)
        cluster_internal_conns.append(conn_options)

    for options in filtered_cluster_options:
        if len(options) == 1:
            option, = options
            for pos, trace in option.items():
                x, y = pos
                grid[y][x] = trace

# print([len(options) for options in filtered_cluster_options])

# print(len(exit_conn))
# print(len(cluster_internal_conns))

# with open("day09grid.txt", "w", encoding="utf-8") as file:
#     for row in grid:
#         file.write(''.join(row))
#         file.write('\n')


t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
