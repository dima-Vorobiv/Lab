from lab11 import f1

data = [
    {"id": 1, "userId": 1, "title": "A", "completed": True},
    {"id": 2, "userId": 1, "title": "B", "completed": False},
]
print(f"Валидно: {f1(data)}")

bad = [{"id": 1, "userId": 1, "title": "A", "completed": "yes"}]
try:
    f1(bad)
except ValueError as e:
    print(f"Ошибка: {e}")
