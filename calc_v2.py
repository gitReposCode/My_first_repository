num_1 = int(input("Введите 1-ое число: "))
sign = input("Введите знак: ")
num_2 = int(input("Введите 2-ое число: "))
if sign == '+':
    res = num_1 + num_2
elif sign == '-':
    res = num_1 - num_2
elif sign == '*':
    res = num_1 * num_2
elif sign == '/':
    res = num_1 / num_2
elif sign == '^':
    res = num_1 ** num_2
print(f"{num_1} {sign} {num_2} = {res}")
