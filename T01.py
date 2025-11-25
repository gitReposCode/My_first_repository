sum_pos = 0
num = None
while num != -1:
    try:
        num = int(input("Введите число: "))
    except ValueError:
        print("Введённое значение должно быть целым числом!")
    else:
        if num > 0:
            sum_pos += num
print(f"Сумма всех введённых положительных чисел: {sum_pos}")
