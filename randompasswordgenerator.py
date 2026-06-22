import random

letters = "abcdefghijklmnopqrstuvwxyz"

password = ""

for _ in range(8):
    password += random.choice(letters)

print(password)