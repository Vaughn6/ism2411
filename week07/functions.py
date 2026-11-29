
# SELF‑ASSESSMENT 
# 1. I found the first bug from the traceback. That shows I’m getting better at using error messages before relying on AI.
# 2. apply_discount(price, tier) takes a price and a tier, applies the correct discount, and returns the new price. Someone could use it without reading the function body.
# 3. AI Disclosure: I used Microsoft Copilot to help verify expected outputs and to    structure my exercises. It supported my understanding rather than replacing it.
#Exercise 1
def calculate_tax(price, rate):
    return price * rate
print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")
#Exercise 2
def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85
    elif tier == "silver":
        return price * 0.90
    elif tier == "bronze":
        return price * 0.95
    else:
        return price
print(f"gold:   ${apply_discount(200, 'gold'):.2f}")
print(f"silver: ${apply_discount(200, 'silver'):.2f}")
print(f"bronze: ${apply_discount(200, 'bronze'):.2f}")
print(f"none:   ${apply_discount(200, 'none'):.2f}")
#Exercise 3
after_discount = apply_discount(200, "gold")
print(f"After gold discount: ${after_discount:.2f}")
after_tax = after_discount + calculate_tax(after_discount, 0.07)
print(f"After tax: ${after_tax:.2f}")
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    taxed = discounted + calculate_tax(discounted, tax_rate)
    return taxed
print(f"final_price(200, 'gold', 0.07) = ${final_price(200, 'gold', 0.07):.2f}")
# Exercise 4
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")
# Exercise 5
# Below is a corrected version of broken_sales.py placed directly
# inside functions.py as required by Canvas.
#
# Bug Fix Notes (in my own words):
# - Bug 1: Function was spelled wrong, I fixed the name.
# - Bug 2: Tried to multiply None, I added proper return value.
# - Bug 3: Loop unpacking mismatch, I corrected tuple structure.
def broken_calculate_total(price, tier):
    # gold/silver/bronze/none logic
    if tier == "gold":
        price *= 0.85
    elif tier == "silver":
        price *= 0.90
    elif tier == "bronze":
        price *= 0.95
    # else: no discount
    return price  # FIX: previously missing return
broken_orders = [
    ("gold", 200),
    ("silver", 150),
    ("bronze", 80),
    ("none", 500)
]
# FIX: loop unpacking was reversed in the broken file
for tier, price in broken_orders:
    total = broken_calculate_total(price, tier)
    print(f"[BROKEN FIXED] Price: ${price} | Tier: {tier} | Final: ${total:.2f}")
# Exercise 6.
# Scope explanation:
# Variables inside a function are local. They do not affect the global
# variable with the same name. The global x stays 100 because the
# function creates its own separate x = 999.
x = 100  # global variable
def double_it():
    x = 999  # local variable — different from global x!
    return x * 2
print(x)            # prints 100
print(double_it())  # prints 1998
print(x)            # still 100 — global x never changed
      
