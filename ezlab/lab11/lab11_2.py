from lab11 import f2

data = [
    {"id": 1, "userId": 5, "title": "A", "completed": True},
    {"id": 2, "userId": 5, "title": "B", "completed": True},
    {"id": 3, "userId": 5, "title": "C", "completed": True},
    {"id": 4, "userId": 10, "title": "D", "completed": True},
    {"id": 5, "userId": 10, "title": "E", "completed": True},
]
print(f"Выполнено: {f2(data)}")
