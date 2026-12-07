with open("input.txt") as f:
    data = f.read()

field = []
for line in data.split("\n"):
    line = line.strip()
    if line:
        field.append(line)

rows = len(field)
cols = len(field[0])
count = 0
for y1, line1 in enumerate(field):
    for x1, c11 in enumerate(line1):
        if c11 != "#":
            continue
        for y2 in range(y1 + 1, cols):
            line2 = field[y2]
            for x2 in range(x1, rows):
                c12 = line2[x2]
                if c12 != "#":
                    continue
                dy = y2 - y1
                dx = x2 - x1
                if ((y1 + dx < cols and x1 - dy >= 0 and field[y1 + dx][x1 - dy] == "#") and
                    (y2 + dx < cols and x2 - dy >= 0 and field[y2 + dx][x2 - dy] == "#")):
                    count += 1
                                
print(count)
