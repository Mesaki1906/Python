# School store inventory checker

# 1. Create stores item name and stock counts
items = ["pencil", "eraser", "notebook", "sharpener", "glue"]
stock_counts = [12, 0, 8, 5, 3]

# 2. Pair items with stock counts into a dictionary
inventory = {item: count for item, count in zip(items, stock_counts)}
print("Full Inventory: ", inventory)

# 3. Filter only the items that are still in stock
in_stock_items = [item for item in items if inventory[item] > 0]
print("Items in stock: ", in_stock_items)

# 4. Ask shopper what item they want to buy
chosen_item = input("What item would you like to buy? ")

# 5. Stop checker if the item is not in stock
if chosen_item not in inventory or inventory[chosen_item] == 0:
    print(chosen_item, "is out of stock!!! stopping the checker...")
    exit()

# 6. Create prices and ask for a markup amount
prices =  [10, 5, 40, 15, 20]
markup = int(input("Enter the markup price to add to every price: "))

# 7. Apply the markup to every price using map()
markup_prices = list(map(lambda p: p + markup, prices))
print("Marked up prices: ", markup_prices)

# 8. Find the marked up price of the chosen item
item_index = items.index(chosen_item)
chosen_price = markup_prices[item_index]
print("Price of", chosen_item, "after markup is: ", chosen_price)

# 9. Reduce stock count after purchase
inventory[chosen_item] = inventory[chosen_item] - 1
print(chosen_item, "Purchased!!! Remaining stock: ", inventory[chosen_item])

# 10. Print final store summary
print("")
print("=== SCHOOL STORE INVENTORY SUMMARY ===")
print("Item bought: ", chosen_item)
print("Price paid: ", chosen_price)
print("Updated inventory: ", inventory)
print("=========================================")
