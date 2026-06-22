x = [1, 2, 3]
y = x
z = x.copy()

variables = {
    "x": x,
    "y": y,
    "z": z
}

for name, obj in variables.items():
    print(f"Name : {name}")
    print(f"Value: {obj}")
    print(f"Type : {type(obj).__name__}")
    print(f"ID  : {id(obj)}")
    print()