# Dictionaries

capitals = {"USA": "Washington",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

# if capitals.get("Russia"):
#     print("That capital exists")
# else:
#     print("That capital doesn't exists")

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})
# capitals.pop("China")
# capitals.popitem()
# capitals.clear()
# keys = capitals.keys()

# for key in capitals.keys():
#     print(key)

# values = capitals.values()
# for value in values:
#     print(value)

items = capitals.items()
print(items)
for key, value in items:
    print(f"{key}: {value}")