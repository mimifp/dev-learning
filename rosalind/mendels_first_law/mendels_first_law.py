input_file = str("./mendels_first_law.txt")

with open(input_file, "r", encoding="utf-8") as f:
    data = f.read().strip().split(" ")


k = int(data[0])
m = int(data[1])
n = int(data[2])
organisms = int(k + m +n)
x = str()

p_k = k / organisms
p_m = m / organisms
p_n = n / organisms

p_A = p_k + (p_m/2)
p_a = (p_m/2) + p_n

p = (p_k * p_A)*k + (p_m * p_A) + (p_m * p_a) + (p_n * p_a)


print(p)
