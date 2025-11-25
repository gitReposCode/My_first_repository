num_1 = int(input("Введите 1-ое число: "))
sign = input("Введите знак: ")
num_2 = int(input("Введите 2-ое число: "))
if sign == '+':
    res = num_1 + num_2
elif sign == '-':
    pass
    res = num_1 - num_2
elif sign == '*':
    res = num_1 * num_2
elif sign == '/':
    if num_2 == 0:
        print("Деление на ноль не поддерживается!")
        exit()
    res = num_1 / num_2
elif sign == '^':
    res = num_1 ** num_2
else:
    print("Оператор не поддерживается!")
    exit()
print(f"{num_1} {sign} {num_2} = {res}")
