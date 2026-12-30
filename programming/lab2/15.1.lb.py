import random

x = 3
y = 4
a = -10
b = 10

m = [[random.randint(a, b) for j in range(y)] for i in range(x)]

with open("matrix.txt", "w", encoding="utf-8") as f:
    for stroka in m:
        s = " ".join(map(str, stroka))
        f.write(s + "\n")

print("записанная матрица:")
for stroka in m:
    print(stroka)

