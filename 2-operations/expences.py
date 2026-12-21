food = int(input("Введите трату на еду: "))
transport = int(input("Введите трату на транспорт: "))
entertainment = int(input("Введите трату на развлечения: "))

summ = food + transport + entertainment
average_value = summ / 3

print("Общая сумма: ", summ)
print("Среднее :", average_value)
