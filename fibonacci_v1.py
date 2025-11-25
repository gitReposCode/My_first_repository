# Вывести последовательность Фибоначчи до вводимого числа включительно
num_1 = 0
num_2 = 1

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

if (index == 0):
    print(num_1)
elif (index == 1):
    print(num_1, num_2)
else:
    print(0, 1, end=' ')
    for _ in range(index - 1):
        fib = num_1 + num_2
        num_1 = num_2
        num_2 = fib
        print(fib, end=' ')
