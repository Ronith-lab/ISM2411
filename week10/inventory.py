# Lab 9 / Module 10 - Inventory List Manager
# Author: Ronith Pottigari
#
# Reflection 1: What surprised me most about how lists work in Python?
# WRITE YOUR 2-3 SENTENCES HERE
#
# Reflection 2: A real business situation where a Python list would have saved time vs. Excel:
# WRITE YOUR 2-3 SENTENCES HERE

# ---------- Exercise 1: Build the list ----------
print("--- Exercise 1 ---")
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# ---------- Exercise 2: Index practice ----------
print("\n--- Exercise 2 ---")
print(inventory[0])                      # first item
print(inventory[-1])                     # last item
middle = len(inventory) // 2
print(inventory[middle])                 # middle item

# ---------- Exercise 3: Slicing ----------
print("\n--- Exercise 3 ---")
print(inventory[:3])                     # first three
print(inventory[-2:])                    # last two
print(inventory[::2])                    # every other item

# ---------- Exercise 4: Modify ----------
print("\n--- Exercise 4 ---")
inventory.append("envelope")
print("After append:", inventory)
inventory.remove("tape")
print("After remove:", inventory)
inventory.sort()
print("After sort:", inventory)

# ---------- Exercise 5: Tuple comparison ----------
print("\n--- Exercise 5 ---")
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError as e:
    print("TypeError caught:", e)
    print("Tuples cannot be changed, which is useful for coordinates because")
    print("a location like NYC should never be accidentally modified.")
print(coords)

# ---------- Exercise 6: Average of a list of sales ----------
print("\n--- Exercise 6 ---")
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print("Total:", total)
print("Count:", count)
print("Average:", average)
print("Best:", max(sales))
print("Worst:", min(sales))

# ---------- Exercise 7: Accumulator pattern ----------
print("\n--- Exercise 7 ---")
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.9, 2))
print("Original:", prices)
print("Discounted:", discounted)

# ---------- Exercise 8: Filter above threshold ----------
print("\n--- Exercise 8 ---")
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for s in sales:
    if s > 300:
        high_sales.append(s)
print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))
