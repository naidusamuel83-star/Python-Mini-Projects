def add(a, b):
    return a+b
def subtract(a, b):
    return a-b
def multiply(a, b):
    return a*b
def division(a, b):
    return a/b
def modulus(a, b):
    return a%b
def power(a, b):
    return a**b
def floor_division(a, b):
    return a//b

num1 = float(input("Enter the First Number: "))
num2 = float(input("Enter the Second Number: "))

operation = input("Enter the Operation (+, -, *, /): ")
try:
    if operation == "+":
        result = add(num1, num2)
    elif operation == "-":
        result = subtract(num1, num2)
    elif operation == "*":
        result = multiply(num1, num2)
    elif operation == "/":
        result = division(num1, num2)
    elif operation == "%":
        result = modulus(num1, num2)
    elif operation == "**":
        result = power(num1, num2)
    elif operation == "//":
        result = floor_division(num1, num2)
    else:
        print("Invalid Operation")

    print(f"The Result is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except Exception as e:
    print(f"An error occurred: {e}")

except ValueError:
    print("Invalid input. Please enter numeric values for numbers.")
