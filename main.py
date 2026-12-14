import json

with open("menu.json", encoding="utf-8") as f:
    foods = json.load(f)

foods_dict = {}

for f in foods:
    name = f.get("name")
    category = f.get("category")
    price = f.get("price")
    foods_dict[name] = price
    if category == "Pizza":
        print(name)

max_food = max(foods_dict, key=foods_dict.get)
min_food = min(foods_dict, key=foods_dict.get)

print(max_food)
print(min_food)
print("Salom Git")
