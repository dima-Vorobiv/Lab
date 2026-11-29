from lab10 import f4

with open("a.txt", "w", encoding="utf-8") as file:
    file.write("1 2 3\n")
with open("b.txt", "w", encoding="utf-8") as file:
    file.write("4 x 5\n")

print(f"Сумма: {f4(['a.txt', 'b.txt', 'nope.txt'])}")
