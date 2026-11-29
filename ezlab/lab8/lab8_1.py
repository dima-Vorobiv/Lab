from lab8 import f1

tex = input("Текст: ")
res = f1(tex)
for i in sorted(res):
    print(f"{i}: {res[i]}")
