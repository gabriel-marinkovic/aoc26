with open("input.txt") as f:
    data = f.read()

field = []
for line in data.split("\n"):
    line = line.strip()
    if line:
        field.append(line)

count = 0
for y1, line in enumerate(field):
    for x1, c11 in enumerate(line):
        if c11 != "#":
            continue
        for x2 in range(x1 + 1, len(line)):
            c12 = line[x2]
            if c12 != "#":
                continue
            width = x2 - x1
            y2 = y1 + width
            if y2 < len(field) and field[y2][x1] == field[y2][x2] == "#":
                count += 1

print(count)
