# Class Fruit Basket organizer

# 1. Create 2 baskets as sets

basket1 = {"apple", "banana", "mango", "apple", "grapes"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1:", basket1)
print("Basket 2:", basket2)

# 2. Add a new fruit to 1st basket

basket1.add("orange")
print("Basket 1 after adding orange:", basket1)

# 3. Find common fruits in both baskets

common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets: ", common_fruits)

# 4. Create an array of fruit counts using the array module

import array as arr
fruit_counts = arr.array('i', [3, 5, 2, 4])
print("Fruit counts array: ", fruit_counts)

# 5. Add new fruit counts to array

fruit_counts.insert(0, 1)
fruit_counts.append(6)
print("Fruit Counts after adding items: ", fruit_counts)

# 6. Count how many times the number 4 appears in the array
count_of_4 = fruit_counts.count(4)
print("Number of times 4 appears in the array: ", count_of_4)

# 7. Reverse order of fruits count in array

fruit_counts.reverse()
print("Fruit counts array reversed: ", fruit_counts)

# 8. Print Final class fruit basket organizer
print("")
print("=== CLASS FRUIT BASKET ORGANIZER ===")
print("Basket 1:", basket1)
print("Basket 2:", basket2)
print("Shared Fruits:", common_fruits)
print("Fruit Counts:", fruit_counts)
print("========================================")
