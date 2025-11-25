sum_income = 0
sum_expenses = 0
amount = int(input("Введите сумму транзакции: "))
if amount == 0:
    print(0)
    exit(0)
while amount != 0:
    sum_income += (amount > 0) * amount
    sum_expenses += (amount < 0) * amount
    amount = int(input("Введите сумму транзакции: "))

print(f"\nДоходы - Расходы = Итог\n{sum_income} - {-sum_expenses} = {sum_income + sum_expenses}")
