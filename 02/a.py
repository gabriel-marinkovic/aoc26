with open("input.txt") as f:
    data = f.read().strip()

sequence = "roygbv"

distances = {}
for ai, a in enumerate(sequence):
    for bi, b in enumerate(sequence):
        distance = sequence.index(b) - sequence.index(a)
        if distance <= 0:
            distance += len(sequence)
        distances[(a, b)] = distance

steps = 0
prev = "r"
for nxt in data:
    steps += distances[(prev, nxt)]
    prev = nxt
    
print(steps)
