from lab10 import f2

# создаём контрольный файл
with open("matrix.txt", "w", encoding="utf-8") as file:
    file.write("2 3\n1 2 3\n4 5 6\n")

print(f"Матрица: {f2('matrix.txt')}")
