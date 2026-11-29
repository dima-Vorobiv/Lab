from lab11 import f1, f2, f3, f4

good = [
    {"id": 1, "userId": 1, "title": "A", "completed": True},
    {"id": 2, "userId": 1, "title": "B", "completed": False},
]
assert f1(good) == True

try:
    f1([{"id": 1, "userId": 1, "title": "A", "completed": "yes"}])
except ValueError:
    pass
else:
    raise AssertionError("должно быть ValueError")

data = [
    {"id": 1, "userId": 5, "title": "A", "completed": True},
    {"id": 2, "userId": 5, "title": "B", "completed": True},
    {"id": 3, "userId": 5, "title": "C", "completed": True},
    {"id": 4, "userId": 10, "title": "D", "completed": True},
    {"id": 5, "userId": 10, "title": "E", "completed": True},
]
assert f2(data) == {5: 3, 10: 2}
assert f3({5: 3, 10: 2}) == [5]
assert f3({5: 3, 10: 3}) == [5, 10]
assert f3({}) == []

v10 = [
    {"id": 1, "userId": 5, "title": "Hi", "completed": False},
    {"id": 2, "userId": 5, "title": "Hello world", "completed": False},
    {"id": 3, "userId": 10, "title": "Long title here", "completed": False},
    {"id": 5, "userId": 5, "title": "12345", "completed": False},
]
assert f4(v10, 5, 5) == [2, 5]
assert f4(v10, 99, 5) == []
assert f4(v10, 5, 100) == []

print("Все проверки пройдены")
