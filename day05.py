import time
t0 = time.perf_counter()

with open("inputs/input05.txt", "r") as File:
    words = File.readline().split()

buttons = [word[1:-1] for word in words]

def operate(num, button):
    if button == 'oct':
        return int(oct(num)[2:])
    
    if button == 'bksp':
        return num // 10

    if button.isnumeric():
        if num == 0:
            return int(button)
        return int(str(num) + button)
    
    if button[0] == '*':
        operand = int(button[1:])
        return num * operand
    
    if button[0] == '/':
        operand = int(button[1:])
        return num // operand
    
    idx = button.find('-')
    a, b = button[:idx], button[idx+2:]
    return int(str(num).replace(a, b))

current = {0}
visited = {0}

for _ in range(3):
    new = set()
    for num in current:
        for button in buttons:
            new.add(operate(num, button))
    current = new.copy()
    visited |= new
ans_p1 = sum(visited)

current, visited = {0}, {0}
while current:
    new = set()
    for num in current:
        for button in buttons:
            new_num = operate(num, button)
            if new_num < 10000:
                new.add(new_num)
    current = new.copy() - visited
    visited |= new
ans_p2 = sum(visited)

t1 = time.perf_counter()
print(f"Part 1 answer: {ans_p1}")
print(f"Part 2 answer: {ans_p2}")
print(f"Time: {(t1 - t0) * 1000 :,.2f}ms")
