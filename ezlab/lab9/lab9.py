# f1 — суммы строк
def f1(n):
    res = []
    for row in n:
        res.append(sum(row))
    return res

# f2 — суммы столбцов
def f2(n):
    if len(n) == 0:
        return []
    res = []
    for j in range(len(n[0])):
        s = 0
        for row in n:
            s += row[j]
        res.append(s)
    return res

# f3 — узор: 0 на диагонали, 1 выше, 2 ниже
def f3(n):
    res = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(0)
            elif i < j:
                row.append(1)
            else:
                row.append(2)
        res.append(row)
    return res

# f4 — вариант 10: элементы с модулем > 4 заменить на 0
def f4(n):
    res = []
    for row in n:
        new_row = []
        for i in row:
            if abs(i) > 4:
                new_row.append(0)
            else:
                new_row.append(i)
        res.append(new_row)
    return res
