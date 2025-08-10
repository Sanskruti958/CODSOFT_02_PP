# Simple Calculator Program

# Taking inputs from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Display operation choices
print("\nSelect operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Get user choice
choice = input("Enter your choice (1/2/3/4): ")

# Perform the calculation
if choice == '1':
    result = num1 + num2
    print(f"The result of addition: {result}")

elif choice == '2':
    result = num1 - num2
    print(f"The result of subtraction: {result}")

elif choice == '3':
    result = num1 * num2
    print(f"The result of multiplication: {result}")

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"The result of division: {result}")
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid choice! Please select a valid operation.")
