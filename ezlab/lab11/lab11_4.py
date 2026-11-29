from lab11 import f4

data = [
    {"id": 1, "userId": 5, "title": "Hi", "completed": False},
    {"id": 2, "userId": 5, "title": "Hello world", "completed": False},
    {"id": 3, "userId": 10, "title": "Long title here", "completed": False},
    {"id": 5, "userId": 5, "title": "12345", "completed": False},
]
print(f"ID (user=5, порог=5): {f4(data, 5, 5)}")
