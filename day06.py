import time, collections, math, itertools
t0 = time.perf_counter()

with open("inputs/input06.txt", "r") as File:
    lines = File.read().splitlines() 

conns = collections.defaultdict(list)
for line in lines:
    light1, after = line.split('-')
    for light2 in after.split(','):
        conns[light1].append(light2)
        conns[light2].append(light1)
n_lights = len(conns)
half_side = int(math.sqrt(n_lights)//2) #horizontal/vertical distance from center to each corner

corners = [light for light, arr in conns.items() if len(arr) == 2]
current, visited = set(corners), set(corners)
while len(current) > 1:
    new = set()
    for light in current:
        new.update(conns[light])
    current = new.copy() - visited
    visited |= current
center = current.pop()
ans_p1 = center

#####Start of Part 2

def getDist(a, b):
    '''get unit distance between light a and light b'''
    step = 0
    current, visited = {a}, {a}
    while current:
        step += 1
        new = set()
        for light in current:
            new.update(conns[light])
        if b in new:
            return step
        current = new.copy() - visited
        visited |= current

def findLight(target, refs):
    '''find possible positions of light given locations of reference lights'''
    lights = refs.keys()

    man_dist = {light0: getDist(light0, target) for light0 in lights}
    #find possible coordinates for target based on distance from each reference light
    options = collections.defaultdict(set)
    for light0 in lights:
        x0, y0 = refs[light0]
        dist = man_dist[light0]
        for dx in range(dist+1):
            dy = dist - dx
            options[light0].add((x0+dx, y0+dy))
            options[light0].add((x0+dx, y0-dy))
            options[light0].add((x0-dx, y0+dy))
            options[light0].add((x0-dx, y0-dy))
    return set.intersection(*options.values())
        
def verifySquare(poss_locs):
    '''verify if set of center and corner positions is valid'''
    x_center, y_center = poss_locs[0]
    for corner_loc in poss_locs[1:]:
        x_corner, y_corner = corner_loc
        if abs(x_corner - x_center) != half_side or abs(y_corner - y_center) != half_side:
            return False
    return True

#provided locations will not give a single answer for light 2026
#So we find possible locaions for center and corners, then we find the combination of center and corners that make a square
#Corner locations should provide a singular location for light 2026
locs = {'1': (47,30), '2': (29, 59), '3': (56,35)}
possible_locs = {}
possible_locs[center] = findLight(center, locs)
for corner in corners:
    possible_locs[corner] = findLight(corner, locs)

order = [center] + corners
for poss_locs in itertools.product(*(possible_locs[k] for k in order)):
    if verifySquare(poss_locs):
        corner_locs = {k: v for k, v in zip(order[1:], poss_locs[1:])}

locs_2026 = findLight('2026', corner_locs)
x_2026, y_2026 = locs_2026.pop()
ans_p2 = f"{x_2026},{y_2026}"

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
