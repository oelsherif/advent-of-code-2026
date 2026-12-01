import time, collections, math
t0 = time.perf_counter()

with open("inputs/input01.txt", "r") as File:
    IDs = [int(line) for line in File.readlines()]

ID_counts = collections.Counter(IDs)
sorted_IDs = sorted(ID_counts, key= ID_counts.get) #sort IDs by count
least_common, most_common = sorted_IDs[:3], sorted_IDs[-3:]
ans_p1 = math.prod(most_common)
ans_p2 = math.prod(least_common)

t1 = time.perf_counter()

print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :.2f}ms")