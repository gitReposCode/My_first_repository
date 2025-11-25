def polindrom(str_inp):
    i = 0
    j = len(str_inp) - 1
    while i <= j and str_inp[i] == str_inp[j]:
        i += 1
        j -= 1
    return i > j

str_inp = input("Введите число: ")
print(polindrom(str_inp))
