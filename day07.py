import time, collections, numpy as np
t0 = time.perf_counter()

with open("inputs/input07.txt", "r") as File:
    lines = File.read().splitlines() 

conns = collections.defaultdict(list)
for line in lines:
    words = line.split()
    if words[2] == 'between':
        conns[words[0]] += [words[3], words[5]]
        conns[words[3]] += [words[0], words[5]]
        conns[words[5]] += [words[0], words[3]]
    elif words[3] == 'from':
        conns[words[0]].append(words[4])
        conns[words[4]].append(words[0])

def findRelated(target):
    '''find other names that are relevant to the target'''
    current, visited = {target}, {target}
    while current:
        new = set()
        for name in current:
            new.update(conns[name])
        current = new.copy() - visited
        visited |= new
    return visited

def find(target):
    target_set = findRelated(target)
    n_vars = len(target_set)
    target_arr = list(target_set)
    idxs = {name: idx for idx, name in enumerate(target_arr)}

    #building the matrix
    rows, B_x, B_y = [], [], []
    for line in lines:
        words = line.split()
        if words[0] not in target_set:
            continue
        row = [0]*n_vars
        if words[2] == 'at':
            name = words[0]
            idx = idxs[name]
            x, y = [int(s) for s in words[3].split(',')]
            row[idx] = 1
            num_x, num_y = x, y
        elif words[2] == 'between':
            name1, name2, name3 = words[0], words[3], words[5]
            idx1, idx2, idx3 = idxs[name1], idxs[name2], idxs[name3]
            row[idx1], row[idx2], row[idx3] = 2, -1, -1
            num_x, num_y = 0, 0
        elif words[3] == 'from':
            name1, name2 = words[0], words[4]
            idx1, idx2 = idxs[name1], idxs[name2]
            dx, dy = [int(s) for s in words[2].split(',')]
            row[idx1], row[idx2] = 1, -1
            num_x, num_y = dx, dy
        rows.append(row)
        B_x.append(num_x)
        B_y.append(num_y)
    A = np.array(rows)

    target_idx = idxs[target]
    sol_x, _, _, _ = np.linalg.lstsq(A, B_x, rcond = None)
    sol_y, _, _, _ = np.linalg.lstsq(A, B_y, rcond = None)
    x = round(sol_x[target_idx])
    y = round(sol_y[target_idx])
    return(x, y)

SHOVEL_loc = find('SHOVEL')
ans_p1 = f"{SHOVEL_loc[0]},{SHOVEL_loc[1]}"
X_loc = find('X')
ans_p2 = f"{X_loc[0]},{X_loc[1]}"

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
