import time
t0 = time.perf_counter()

with open("inputs/input07.txt", "r") as File:
    lines = File.read().splitlines() 

loc_instructions = {}
for line in lines:
    words = line.split()
    loc_instructions[words[0]] = words[2:]

def getLoc(target):
    '''get coordinates of target'''
    words = loc_instructions[target]
    if words[0] == 'at':
        x, y = [int(s) for s in words[1].split(',')]
        return (x, y)
    
    if words[0] == 'between':
        x1, y1 = getLoc(words[1])
        x2, y2 = getLoc(words[3])
        x, y = (x1 + x2)//2, (y1+y2)//2
        return (x, y)
    
    if words[1] == 'from':
        dx, dy = [int(s) for s in words[0].split(',')]
        x0, y0 = getLoc(words[2])
        x, y = x0 + dx, y0 + dy
        return x, y

SHOVEL_loc = getLoc('SHOVEL')
ans_p1 = f"{SHOVEL_loc[0]},{SHOVEL_loc[1]}"
# X_loc = getLoc('X')
# ans_p1 = f"{X_loc[0]},{X_loc[1]}"

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
