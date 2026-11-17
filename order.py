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


key = list(food.keys())
values = list(food.values())
for key in keys:
    print(f"{key} is {food[key]}")

        