def recFunc(number: int):
    if number == 100:
        return
    recFunc(number + 1)
    print(number)

recFunc(0)

