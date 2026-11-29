# Reflection
# 1. What is the most surprising thing about how lists work in Python compared to what you expected coming in?  One surprising thing about Python lists is how easy it is to access and modify data usingindexing and slicing. I did not expect lists to have so many built-in features for selecting groups of items or changing content quickly.
# 2. Describe one real business situation where a Python list would have saved you time compared to doing it manually in Excel. A Python list could be used to store and analyze weekly sales figures automatically instead of manually entering formulas in Excel. This would save time when calculating totals, averages, and identifying the highest and lowest sales values.
# EXERCISE 1
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))
# EXERCISE 2
middle_index = len(inventory) // 2
print(inventory[0])           # first item
print(inventory[-1])          # last item
print(inventory[middle_index]) # middle item
# EXERCISE 3
print(inventory[:3])      # first three items
print(inventory[-2:])     # last two items
print(inventory[::2])     # every other item
# EXERCISE 4
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)
# EXERCISE 5
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError:
    print("TypeError caught: tuples are immutable, which makes them useful for storing coordinates that should not change.")
print(coords)
# EXERCISE 6
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print("Total:", total)
print("Count:", count)
print("Average:", average)
print("Best:", max(sales))
print("Worst:", min(sales))
# EXERCISE 7
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.9, 2))
print("Original:", prices)
print("Discounted:", discounted)
# EXERCISE 8
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for sale in sales:
    if sale > 300:
        high_sales.append(sale)
average_high = sum(high_sales) / len(high_sales)
print("High Sales:", high_sales)
print("Count:", len(high_sales))
print("Avg:", round(average_high, 2))