width = int(input("Введите ширину квадрата: "))
sign = input("Введите символ, используемый для построения: ")
for i in range(width):
    for j in range(width):
        print(" " if i > 0 and i < width -1 and j > 0 and j < width - 1 else sign, end="")

        # if i > 0 and i < width -1 and j > 0 and j < width - 1:
        #     print(" ", end="")
        # else:
        #     print(sign, end="")
    print()
