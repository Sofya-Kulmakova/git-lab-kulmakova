tree = {}
vse = {}

with open("14.txt") as file:
    n = int(file.readline())
    for i in range(n - 1):
        child, parent = file.readline().split()
        vse[child] = 0
        vse[parent] = 0
        if parent not in tree:
            tree[parent] = []
        tree[parent].append(child)


def schet(name):
    if name not in tree:
        return 0
    summa = 0
    for c in tree[name]:
        summa += 1 + schet(c)
    return summa


for name in sorted(vse):
    print(name, schet(name))
