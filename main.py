import json

with open("menu.json", encoding="utf-8") as f:
    foods = json.load(f)

print(foods)