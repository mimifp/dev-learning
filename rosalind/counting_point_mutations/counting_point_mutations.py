input_file = str("./counting_point_mutations.txt")

with open(input_file, "r", encoding="utf-8") as f:
    data = f.read().splitlines()

distance = 0

for i in range(0, len(data[0])):
    ref = data[0][i]
    mut = data[1][i]

    if ref != mut:
        distance += 1
    else:
        continue

print(distance)