import json

FILE = "data.json"

def load():
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def show(data):
    if len(data) == 0:
        print("Нет записей")
        return
    for i in sorted(data, key=lambda x: x["id"]):
        status = "напечатан" if i["completed"] else "не напечатан"
        print(f"{i['id']}. {i['title']} | {i['category']} | {i['amount']} стр. | {status}")

def add(data):
    title = input("Название: ").strip()
    category = input("Категория: ").strip()
    amount = int(input("Страниц: "))
    new_id = max([i["id"] for i in data], default=0) + 1
    data.append({"id": new_id, "title": title, "category": category, "amount": amount, "completed": False})
    save(data)
    print(f"Добавлен #{new_id}")

def mark(data):
    n = int(input("ID: "))
    for i in data:
        if i["id"] == n:
            i["completed"] = True
            save(data)
            print(f"Заказ #{n} отмечен")
            return
    print("Не найдено")

def total(data):
    s = 0
    for i in data:
        s += i["amount"]
    print(f"Всего страниц: {s}")

def main():
    data = load()
    while True:
        print("\n1. Показать  2. Добавить  3. Отметить  4. Сумма  0. Выход")
        cmd = input("Команда: ")
        if cmd == "1":
            show(data)
        elif cmd == "2":
            add(data)
        elif cmd == "3":
            mark(data)
        elif cmd == "4":
            total(data)
        elif cmd == "0":
            break
        else:
            print("Неизвестная команда")

if __name__ == "__main__":
    main()
