
print("-----------------Welcome to PLP Arinthmetic with Python--------------------")
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
operator = input("Enter the operator (e.g. +, -, *, /): ")

# calculate
if operator == "+":
    result = number1 + number2
elif operator == "-":
    result = number1 - number2
elif operator == "*":
    result = number1 * number2
elif operator == "/":
    if number2 != 0:
        result = number1 / number2
    else:
        print("Error: Cannot divide by zero!")
        exit()
else:
    print("Error: Invalid operator! Please use +, -, *, or /")
    exit()

# Displ the result
print(f"{number1} {operator} {number2} = {result}")
    
