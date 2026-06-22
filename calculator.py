num1 = float(input("Enter the First Number: "))
num2 = float(input("Enter the Second Number: "))

operation = input("Enter the Operation (+, -, *, /): ")

try:
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1  - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        result = num1 / num2
    else:
        print("Invalid Operation")

    print(f"The Result is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except Exception as e:
    print(f"An error occurred: {e}")

except ValueError:
    print("Invalid input. Please enter numeric values for numbers.")

