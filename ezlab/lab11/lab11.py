# f1 — валидация списка todos
def f1(n):
    if not isinstance(n, list):
        raise ValueError("Корень должен быть списком")
    ids = set()
    for i in n:
        if not isinstance(i, dict):
            raise ValueError("Запись должна быть словарём")
        if type(i.get("id")) is not int or i["id"] <= 0:
            raise ValueError("id положительный целый")
        if i["id"] in ids:
            raise ValueError("id уникальный")
        ids.add(i["id"])
        if type(i.get("userId")) is not int or i["userId"] <= 0:
            raise ValueError("userId положительный целый")
        if not isinstance(i.get("title"), str) or len(i["title"].strip()) == 0:
            raise ValueError("title непустая строка")
        if type(i.get("completed")) is not bool:
            raise ValueError("completed bool")
    return True

# f2 — количество выполненных задач на каждого userId
def f2(n):
    res = {}
    for i in n:
        uid = i["userId"]
        res[uid] = res.get(uid, 0) + (1 if i["completed"] else 0)
    return res

# f3 — пользователи с максимумом выполненных
def f3(n):
    if len(n) == 0:
        return []
    maxx = max(n.values())
    res = []
    for i in n:
        if n[i] == maxx:
            res.append(i)
    return sorted(res)

# f4 — вариант 10: задачи пользователя, длина названия >= порога
def f4(n, m, p):
    res = []
    for i in n:
        if i["userId"] != m:
            continue
        if len(i["title"]) < p:
            continue
        res.append(i["id"])
    return res
