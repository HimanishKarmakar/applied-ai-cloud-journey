x = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
y = float(input("Enter second number: "))

if operator == "+":
    result = x + y
elif operator == "-":
    result = x - y
elif operator == "*":
    result = x * y
elif operator == "/":
    if y != 0:
        result = x / y
    else:
        result = "Error: Division by zero"
else:
    result = "Error: Invalid operator"

print("Result:", round(result, 2))