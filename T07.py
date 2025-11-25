def func(lst_1, lst_2) -> list:
    lst_res = list()
    sum = 0
    pow = 0
    for elem in lst_1:
        sum += elem * 10 ** pow
        pow += 1
    pow = 0
    for elem in lst_2:
        sum += elem * 10 ** pow
        pow += 1
    while sum:
        lst_res.append(sum % 10)
        sum //= 10
    return lst_res


print(func([3, 4, 2], [4, 6, 8]))
# 243 + 864 = 1107 [7, 0, 1, 1]