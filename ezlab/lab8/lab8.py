# f1 — частотность слов
def f1(n):
    res = {}
    for i in n.lower().split():
        i = i.strip(".,!?;:")
        if len(i) > 0:
            res[i] = res.get(i, 0) + 1
    return res

# f2 — общие элементы двух списков (пересечение множеств)
def f2(n, m):
    return sorted(set(n) & set(m))

# f3 — все уникальные элементы двух списков (объединение)
def f3(n, m):
    return sorted(set(n) | set(m))

# f4 — вариант 10: печатные заказы, сумма amount по категориям
def f4(n):
    res = {}
    for i in n:
        c = i["category"]
        res[c] = res.get(c, 0) + i["amount"]
    return res
