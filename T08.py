# строка -
# строку максимальной длины без повторяющихся символов
# "abcabcdf"

def func(string: str) -> int:
    length = 0
    for i in range(len(string)):
        counter = 0
        str_res = ""
        for sign in string[i:]:
            if sign in str_res:
                break
            str_res += sign
            counter += 1
        if counter > length:
            length = counter
    return length


print(func("abcaedrf123456abcdf"))
