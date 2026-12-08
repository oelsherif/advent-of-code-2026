import time, math
t0 = time.perf_counter()

with open("inputs/input08.txt", "r") as File:
    lines = File.read().splitlines() 

#PLAN
#For each character in the password, we'll find out which step it was generated on
#then trace it back to the original seed
    
#MATH
#The added string at step N is of length N
#The Total added string (L) at step N is N(N+1)/2
#When the total string added is L, the last step performed is step (N = sqrt(1+8L)-1)/2


padding = 100000000000000

seed = lines[0].split()[1]
pass_start = int(lines[1].split()[2]) 
pass_len = int(lines[2].split()[2])

s = seed
seed_len = len(seed)

def getStep(k):
    '''find step N at which kth character was generated'''
    L = k - seed_len + 1
    N = math.ceil((-1+math.sqrt(1+8*L))/2)
    return N

def triangle(n):
    '''get nth triangular number'''
    return n*(n+1)//2

def getChar(k):
    '''find kth character in string'''
    seed_len = len(seed)
    if k < seed_len:
        return seed[k]
    N = getStep(k)
    k_start = seed_len + triangle(N-1) #start of the section generated at step N
    r_diff = k - k_start
    old_k = 2*N - r_diff - 2
    return getChar(old_k)

def getPassword(start, len):
    '''find the password'''
    s = ''
    for k in range(start-1, start+len-1):
        s += getChar(k)
    return s

ans_p1 = getPassword(pass_start, pass_len)
ans_p2 = getPassword(pass_start + padding, pass_len)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
