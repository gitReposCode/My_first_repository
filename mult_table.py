last_num = 20
print("     ", end="")
for i in range(last_num):
    if i + 1 < 10:
        print("0", end="")
    print(f"0{i + 1} ", end="")
print("\n     ", end="")
for i in range(last_num):
    print(" |  ", end="")
print()
for i in range(last_num):
    if i + 1 < 10:
        print("0", end="")
    print(f"{i + 1} - ", end="")
    for j in range(last_num):
        res = (i + 1) * (j + 1)
        if res < 10:
            print("00", end="")
        elif res < 100:
            print("0", end="")
        print(res, end=' ')
    print()
