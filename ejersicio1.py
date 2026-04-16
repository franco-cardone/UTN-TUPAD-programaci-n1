client_name = input("ingrese nombre del cliente")
while not client_name.isalpha():
    print("error: ingrese únicamente letras")
    client_name = input("ingrese nombre del cliente")
products_quantity = input("ingrese la cantidad de productos a comprar")
while not products_quantity.isdigit() or products_quantity == "0":
    print("error: la cantidad ingresada no es válida. solo ingrese números positivos")
    products_quantity = input("ingrese la cantidad de productos a comprar")
products_quantity = int(products_quantity)
results = ""
total = 0
total_with_discount = 0
for product in range(1, products_quantity + 1):
    price = input("ingrese el precio")
    while not price.isdigit():
        print("error: el precio ingresado no es válido. solo ingrese números positivos y sin decimales")
        price = input("ingrese el precio")
    price = int(price)
    answer = input("¿el producto tiene un descuento? (s/n)").lower().strip()
    while answer != "s" and answer != "n":
        print("error: ingrese una respuesta válida, s/n")
        answer = input("¿el producto tiene un descuento? (s/n)").lower().strip()
    if answer == "s":
        discount = (price * 10) / 100
        discount_answer = "s"
        print("descuento aplicado")
    else:
        discount_answer = "n"
        discount = 0
        print("descuento no aplicado")
    results += f"producto {product} - precio: {price} - descuento (s/n): {discount_answer}\n"
    price_with_discount = price - discount
    total += price
    total_with_discount += price_with_discount
saves = total - total_with_discount
average = total / products_quantity
print(f"cliente: {client_name}\n\ncantidad de productos: {products_quantity}\n\n{results}\n\ntotal sin descuentos: {total}\n\ntotal con descuentos: {total_with_discount:.2f}\n\nhaorro: {saves}\n\npromedio por producto: {average:.2f}")