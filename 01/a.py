import collections

with open("input.txt") as f:
    lines = f.readlines()

xs = collections.Counter(map(lambda x: int(x.strip()), lines)).most_common(3)

result = 1
for x, _ in xs:
    result *= x
print(result)
