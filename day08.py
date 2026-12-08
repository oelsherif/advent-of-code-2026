import time
t0 = time.perf_counter()

with open("inputs/input08.txt", "r") as File:
    lines = File.read().splitlines() 

seed = lines[0].split()[1]
pass_start = int(lines[1].split()[2]) - 1
pass_len = int(lines[2].split()[2])
pass_end = pass_start + pass_len

s = seed
N = 0

while len(s) <= pass_end:
    N += 1
    new = s[N-1:2*N-1][::-1]
    s += new

ans_p1 =s[pass_start:pass_end]

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
#print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
