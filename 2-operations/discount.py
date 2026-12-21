price = float(input("Введите цену товара: "))
sale = float(input("Введите процент скидки: "))

price_on_sale = price - ((price * sale) / 100 )
print("Цена со скидкой: ", price_on_sale)
