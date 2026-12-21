food = float(input("Введите трату на еду: "))
transport = float(input("Введите трату на транспорт: "))
entertainment = float(input("Введите трату на развлечения: "))

summ = food + transport + entertainment
average_value = summ / 3

print("Общая сумма: ", summ)
print("Среднее :", average_value)
