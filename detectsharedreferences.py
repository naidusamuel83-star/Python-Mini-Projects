x = [1, 2, 3]
y = x
z = x.copy()

variables = {
    "x": x,
    "y": y,
    "z": z
}

names = list(variables.keys())

for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a = names[i]
        b = names[j]

        if variables[a] is variables[b]:
            print(f"{a} and {b} reference the same object.")
        else:
            print(f"{a} and {b} reference different objects.")