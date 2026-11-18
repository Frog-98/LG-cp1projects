#LG, Order

food = {
    "drinks": {
        "Coke": 11.50,
        "Sprite": 11.50,
        "water": 8.25
    },
    "main_courses": {
        "Burger": 22.50,
        "Bacon Burger": 28.75,
        "Hotdog": 21.25
    },
    "sides": {
        "Fries": 16.50,
        "Salad": 24.00,
        "ketchup": 6.00
    }
}

for category, items in food.items():
    print(f"\n    {category.replace('_', ' ').title()}    ")
    for item, price in items.items():
        print(f"{item}: ${price:.2f}")

order = {}

item = input("What would you like to order?").strip()


price = 0
for category_items in food.values():
    if item in category_items:
        price = category_items[item]
        break

if price is not 0:
    qty = int(input("How many do you want?"))
    if item in order:
        order[item]["qty"] += qty
    else:
        order[item] = {"qty": qty, "price": price}
else:
    print("Invalid item")
