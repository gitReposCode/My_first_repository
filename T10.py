def fib(num_1 : int, num_2 : int, ind : int) -> int:
    if ind == -1:
        return 0
    fib = num_1 + num_2
    num_1 = num_2
    num_2 = fib

    ind -= 1

    fib(num_2, fib, ind)

    return fib

index = int(input("Введите порядковый номер числа Фибоначчи: "))

num_1 = 0
num_2 = 1

fib = 0

if (index == 0):
    fib = num_1
elif (index == 1):
    fib = num_2
else:
    for _ in range(index - 1):
        fib = num_1 + num_2
        num_1 = num_2
        num_2 = fib

print(fib)
