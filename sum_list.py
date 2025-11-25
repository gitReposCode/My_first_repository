sum = 0
arr = list()

num = int(input("Введите число: "))

while num != -1:
    sum += num
    arr.append(num)
    num = int(input("Введите число: "))

if len(arr) == 0:
    print(0)
    exit()

str_res = str(arr[0])

for i in range(1, len(arr)):
    str_res += " + " + str(arr[i])

print(str_res, "=", sum)
