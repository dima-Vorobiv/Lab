from lab10 import f2, f3, f4

with open("t1.txt", "w", encoding="utf-8") as file:
    file.write("2 3\n1 2 3\n4 5 6\n")
assert f2("t1.txt") == [[1, 2, 3], [4, 5, 6]]

with open("t2.txt", "w", encoding="utf-8") as file:
    file.write("x")
assert f3("t2.txt") == "x"
assert f3("nope.txt") == ""

with open("t3.txt", "w", encoding="utf-8") as file:
    file.write("10 20\n")
with open("t4.txt", "w", encoding="utf-8") as file:
    file.write("abc 5\n")
assert f4(["t3.txt", "t4.txt", "nope.txt"]) == 30
assert f4([]) == 0

print("Все проверки пройдены")
