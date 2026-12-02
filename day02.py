import time, collections
t0 = time.perf_counter()

with open("inputs/input02.txt", "r") as File:
    program = File.readline().rstrip('\n')

way_idx = {char: i for i, char in enumerate('roygbv')}
def getDiff(char1, char2):
    '''get distance between char1 and char2'''
    idx1, idx2 = way_idx[char1], way_idx[char2]
    diff = (idx2 - idx1 - 1) % 6 + 1
    return diff

def getDistance(program):
    '''get total distance traveled by robot'''
    current, dist = 'r', 0
    for char in program:
        dist += getDiff(current, char)
        current = char
    return dist

def optimizeProg(program):
    '''rearrange the program to maximize travel distance'''
    counts = collections.Counter(program)
    new_program = ''
    for char in 'rvbgyo':
        new_program += char * counts[char]
    return new_program

ans_p1 = getDistance(program)
ans_p2 = getDistance(optimizeProg(program))
t1 = time.perf_counter()

print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :.2f}ms")
