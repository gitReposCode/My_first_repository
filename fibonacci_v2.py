# Вывести последовательность Фибоначчи до вводимого числа включительно
num_1 = -1 # мнимый член с индексом -2
num_2 = 1 # мнимый член с индексом -1

index = None
while True:
    try:
        index = int(input("Введите порядковый номер числа Фибоначчи: "))
    except ValueError:
        print("Порядковый номер должен быть целым числом!")
    else:
        if index < 0:
            print("Порядковый номер должен быть неотрицательным числом!")
        else:
            break

for _ in range(index + 1):
    fib = num_1 + num_2
    num_1 = num_2
    num_2 = fib
    print(fib, end=' ')
