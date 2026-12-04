import time
from itertools import zip_longest
t0 = time.perf_counter()

with open("inputs/input04.txt", "r") as File:
    codes = File.read().splitlines() 

def getCore(s1, s2):
    ''' return common list of instructions compatible with s1 and s2, return -1 if doesn't exist'''
    core = ''
    for c1, c2 in zip_longest(s1, s2, fillvalue='?'):
        if c1 == '?':
            core += c2
        elif c2 == '?':
            core += c1
        elif c1 == c2:
            core += c1
        else:
            return -1
    return core

def getMinLen(code):
    '''return smallest length of instructions that can replicate the barcode'''
    n = len(code)
    for k in range(1, n+1):
        chunks = [code[i: i+k] for i in range(0, n, k)]
        core = '?'*k
        for chunk in chunks:
            core = getCore(chunk, core)
            if core == -1:
                break
        else:
            return k

ans_p1 = 0
for code in codes:
    ans_p1 += getMinLen(code)

one_code = ''.join(codes)
ans_p2 = getMinLen(one_code)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
