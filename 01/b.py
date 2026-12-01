import collections

with open("input.txt") as f:
    lines = f.readlines()

xs = collections.Counter(map(lambda x: int(x.strip()), lines)).most_common()

result = 1
for x, _ in xs[-3:]:
    result *= x
print(result)
