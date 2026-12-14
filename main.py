import json

with open("menu.json", encoding="utf-8") as f:
    foods = json.load(f)

for f in foods:
    name = f.get("name")
    category = f.get("category")
    if category == "Pizza":
        print(name)