# f(список, число)
# найти сумму двух чисел которые в сумме дают число и вернуть индексы
# если таких чисел нет вернуть -1

def func(lst: list, sumOfTwo: int) -> str:
    for i in range(len(lst)):
        j = i + 1
        for j in range(len(lst)):
            if lst[i] + lst[j] == sumOfTwo:
                return f"ind_1 = {i}, ind_1 = {j}"
    return "-1"


print(func([0, -2, 3, 4, 2, 17, 10], 15))
