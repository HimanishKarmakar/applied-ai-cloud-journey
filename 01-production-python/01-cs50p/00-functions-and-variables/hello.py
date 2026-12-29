name = input("What is your name? ").strip()
print("Hello,", name)
print("Hello, " + name)
print(f"Hello, {name}")

# Capitalizing the first letter of the name
print("Hello,", name.capitalize())

# Capitalize user's name
print("Hello,", name.title())

# Split user's name into first and last name
first_name, last_name = name.split(" ")
print("Hello,", first_name.capitalize(), last_name.capitalize())
print("Hello,", first_name.capitalize())
print("Hello, Mr." + last_name.capitalize())