import time
from functools import cache
t0 = time.perf_counter()

with open("inputs/input11.txt", "r") as File:
    lines = File.read().splitlines()

def getRule(line):
    '''get the rule from line'''
    words = line.split()
    if words[2] == 'acc':
        X = int(words[4])
        instruction = ('A', X)
    else:
        X = int(words[2])
        instruction = ('B', X)
    if len(words) == 5:
        cond_exp = None
    else:
        symbol, Y = words[7], int(words[8])
        cond_exp = (symbol, Y)
    return (instruction, cond_exp)

rules = [getRule(line) for line in lines]

@cache
def execute(acc, rule):
    '''modify acc depending on line instructions'''
    instruction, cond_exp = rule[0], rule[1]
    if not cond_exp:
        cond = True
    else:
        symbol, Y = cond_exp
        if symbol == '>' and acc > Y:
            cond = True
        elif symbol == '<' and acc < Y:
            cond = True
        else:
            cond = False
    if cond == False:
        return acc
    inst_type, X = instruction
    if inst_type == 'A':
        return acc + X
    else:
        return X - acc

@cache    
def reverse(res, rule):
    '''return possible values that when executed would return result'''
    val1 = res #first possibility
    instruction, cond_exp = rule[0], rule[1]
    inst_type, X = instruction
    if inst_type == 'A':
        val2 = res - X
    else:
        val2 = X - res
    return {val for val in [val1, val2] if execute(val, rule) == res}

acc = 2026
for rule in rules:
    acc = execute(acc, rule)
ans_p1 = acc

# pool = {2026}
# for i, rule in enumerate(rules[::-1]):
#     new_pool = set()
#     for res in pool:
#         new_pool |= reverse(res, rule)
#     pool = new_pool.copy()
#     print(i, len(pool))

# ans_p2 = len(pool)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
