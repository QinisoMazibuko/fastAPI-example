users = [
    {"name": "Q", "age": 28},
    {"name": "Tumi", "age": 34},
    {"name": "Alex", "age": 40},
]

over_30 = [u["name"] for u in users if u["age"] > 30]
print(over_30)  # ['Tumi', 'Alex']
