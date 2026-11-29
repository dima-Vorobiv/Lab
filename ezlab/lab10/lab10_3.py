from lab10 import f3

print(f"Несуществующий файл: {f3('nope.txt')!r}")

with open("hello.txt", "w", encoding="utf-8") as file:
    file.write("Hello")
print(f"Существующий файл: {f3('hello.txt')!r}")
