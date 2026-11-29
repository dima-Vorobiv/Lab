from lab8 import f4

records = [
    {"title": "Заказ A", "category": "печать", "amount": 10},
    {"title": "Заказ B", "category": "дизайн", "amount": 4},
    {"title": "Заказ C", "category": "печать", "amount": 7},
]
print(f"Сводка: {f4(records)}")
