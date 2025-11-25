num_str = input("Введите число: ")

if num_str == "-1":
    print(0)
    exit()
str_res = num_str
sum = int(num_str)

while True:
    num_str = input("Введите число: ")
    if num_str == "-1":
        break
    str_res += " + " + num_str
    sum += int(num_str)

str_res += " = " + str(sum)

print(str_res)
