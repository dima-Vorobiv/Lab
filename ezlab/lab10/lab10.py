# f1 — чтение целого > 0 с повтором
def f1():
    while True:
        s = input("Целое > 0: ")
        try:
            n = int(s)
        except ValueError:
            print("Не целое число")
        else:
            if n > 0:
                return n
            print("Должно быть больше нуля")

# f2 — чтение матрицы из файла
def f2(path):
    with open(path, "r", encoding="utf-8") as file:
        rows, cols = map(int, file.readline().split())
        matrix = []
        for line in file:
            row = [int(i) for i in line.split()]
            if len(row) != cols:
                raise ValueError("Неверное количество чисел")
            matrix.append(row)
        if len(matrix) != rows:
            raise ValueError("Неверное количество строк")
    return matrix

# f3 — безопасное чтение файла
def f3(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return ""

# f4 — вариант 10: сумма чисел во всех файлах
def f4(paths):
    s = 0
    for p in paths:
        try:
            with open(p, "r", encoding="utf-8") as file:
                for line in file:
                    for i in line.split():
                        s += int(i)
        except (FileNotFoundError, ValueError):
            continue
    return s
