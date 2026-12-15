basket1 = {"Apple","Banana","Mango","Grape","Watermelon"}
basket2 = {"Apple","Watermelon","Kiwi","Gova","Mango","Watermelon"}
print("Basket 1:",basket1)
print("Basket 2:",basket2)

basket2.add("orange")
print("Baskket2 after adding orange:",basket2)

common_fruits = basket1.intersection(basket2)
print("Fruit in both the baskets:",common_fruits)

import array as arr
fruit_counts = arr.array('i',[3,5,2,4])
print("Fruits count array:",fruit_counts)

fruit_counts.insert(0,1)
fruit_counts.append(6)
print("Fruit count after adding items:",fruit_counts)

count_of_4 = fruit_counts.count(4)
print("Number of times 4 appers:",count_of_4)

fruit_counts.reverse()
print("Reversed fruit counts array:",fruit_counts)
