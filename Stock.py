items = ["pencil","pen","notebook","glue"]
stock_counts = [12,36,10,0]

inventory = {item: count for item,count in zip(items,stock_counts)}
print("Full Inventory:",inventory)

in_stock_items = [item for item in items if inventory[item]>0 ]
print("Items In Stock:",in_stock_items)

chosen_item = input("Wich item do you want to buy")

if chosen_item  not in inventory or inventory[chosen_item] == 0:
    print(chosen_item,"is out of stock")