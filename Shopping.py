
print("===== WELCOME TO MY SHOP =====")

products = {
    "1": ["Apple", 30],
    "2": ["Banana", 10],
    "3": ["Milk", 50],
    "4": ["Bread", 40],
    "5": ["Chocolate or dark chocolate", 20,250]
}

cart = []
total = 0

while True:
    print("----- PRODUCTS -----")

    for key, value in products.items():
        print(key, value[0], "- Rs.", value[1])

    choice = input("Enter product number (or 0 to checkout): ")

    if choice == "0":
        break

    if choice in products:
        quantity = int(input("Enter quantity: "))

        name = products[choice][0]
        price = products[choice][1]

        cart.append([name, price, quantity])
        print(name, "added to cart!")
    else:
        print("Invalid product number!")

print("===== YOUR BILL =====")

for item in cart:
    name = item[0]
    price = item[1]
    quantity = item[2]

    cost = price * quantity
    total = total + cost

    print(name, "x", quantity, "=", cost)
print("Total Amount: Rs.", total)
print("Thank you for shopping!")