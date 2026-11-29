from lab8 import f1, f2, f3, f4

assert f1("Python, python! SQL") == {"python": 2, "sql": 1}
assert f1("!!!") == {}

assert f2(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert f3(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert f2([], ["a"]) == []
assert f3([], ["a"]) == ["a"]

rec = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
assert f4(rec) == {"основное": 7, "дополнительное": 2}
assert f4([]) == {}

print("Все проверки пройдены")
