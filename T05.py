def calc(num_1: float, sign: str, num_2: float) -> str:
    match sign:
        case '+':
            res = num_1 + num_2
        case '-':
            res = num_1 - num_2
        case '*':
            res = num_1 * num_2
        case '/':
            res = num_1 / num_2
        case '^':
            res = num_1 ** num_2
        case _:
            return "Данная операция не поддерживается!"
    return f"{num_1} {sign} {num_2} = {res}"


num_1 = int(input("Введите 1-ое число: "))
sign = input("Введите знак операции: ")
num_2 = int(input("Введите 2-ое число: "))

print(calc(num_1, sign, num_2))
