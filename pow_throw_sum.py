# Возведение в степень через сумму
number = int(input("Enter the number: "))
indicator = int(input("Enter the indicator: "))
res = number
increment = number
while indicator > 1:
    i = 1
    while i < number:
        res += increment
        i += 1
    increment = res
    indicator -= 1

print(f"The power is: {res}")
