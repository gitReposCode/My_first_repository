word_1 = input("Введите слово № 1: ")
word_2 = input("Введите слово № 2: ")

if len(word_1) != len(word_2):
    print(False)
    exit(0)

flag = True
for symb in word_1:
    if symb not in word_2:
        flag = False

print(flag)
