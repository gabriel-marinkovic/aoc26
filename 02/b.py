import collections


with open("input.txt") as f:
    data = f.read().strip()

sequence = "roygbv"

distances = {}
for ai, a in enumerate(sequence):
    for bi, b in enumerate(sequence):
        distance = (sequence.index(b) - sequence.index(a))
        if distance <= 0:
            distance += len(sequence)            
        distances[(a, b)] = distance

field_to_distances = collections.defaultdict(list)
for (prev, succ), distance in distances.items():
    field_to_distances[prev].append((succ, distance))
for distances in field_to_distances.values():
    distances.sort(key=lambda x: x[1], reverse=True)

steps = 0
prev = "r"
remaining_instructions = collections.Counter(data)
remaining_total = len(data)
while remaining_total:
    for next_candidate, distance in field_to_distances[prev]:
        if remaining_instructions[next_candidate] > 0:
            remaining_instructions[next_candidate] -= 1
            remaining_total -= 1
            steps += distance
            prev = next_candidate
            break
    else:
        raise RuntimeError

print(steps)
