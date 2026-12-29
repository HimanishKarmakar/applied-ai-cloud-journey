x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

if x < y:
    print(f"{x} is less than {y}")
elif x > y:
    print(f"{x} is greater than {y}")
elif x == y:
    print("Both numbers are equal")