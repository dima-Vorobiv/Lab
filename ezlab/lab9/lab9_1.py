from lab9 import f1

rows = int(input("Строк: "))
cols = int(input("Столбцов: "))
m = []
for _ in range(rows):
    m.append([int(i) for i in input().split()][:cols])
print(f"Суммы строк: {f1(m)}")
