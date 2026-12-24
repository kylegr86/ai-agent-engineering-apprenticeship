print("Welcome to my Python Calculator!")

number1 = float(input("Enter your first number:"))
number2 = float(input("Enter your second number:"))

operation = input("Choose an operation (+, -, *, /): ")
if operation == "+":
    print("You chose addition!")
    result = number1 + number2
elif operation == "-":
    print("You chose subtraction!")
    result = number1 - number2
elif operation == "*":
    print("You chose multiplication!")
    result = number1 * number2
elif operation == "/":
    print("You chose division!")

    if number2 == 0:
        print("Error: Cannot divide by zero.")
        result = None
    else:
        result = number1 / number2
else: 
    print("Invalid operation selected.")
    result = None
print("The answer is:", result)