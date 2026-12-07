def solve(barcode):
    for instructions in range(1, len(barcode) + 1):
        barcode_padded = barcode
        groups = len(barcode) // instructions
        if len(barcode) % instructions != 0:
            barcode_padded += "?" * (instructions - (len(barcode) % instructions))
            groups += 1

        sequences = []
        for i in range(0, len(barcode_padded), instructions):
            sequences.append(barcode_padded[i:i + instructions])

        ok = True
        for i in range(len(sequences[0])):
            colors = set(sequence[i] for sequence in sequences) - {"?"}
            if len(colors) > 1:
                ok = False
                break
        if ok:
            print(barcode, "->", instructions)
            return instructions

    raise RuntimeError


with open("input.txt") as f:
    data = f.read()

barcodes = []
for line in data.split("\n"):
    line = line.strip()
    if line:
        barcodes.append(line)

total = 0
for x in barcodes:
    total += solve(x)

print("a:", total)
print("b:", solve("".join(barcodes)))
