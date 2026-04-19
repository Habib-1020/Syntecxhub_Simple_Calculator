

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def calculate(num1, operator, num2):     #Calculate function
    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)
    else:
        return "Invalid operator"

def main():                           # Main programm
    while True:
        print("\n--- Simple Calculator ---")
        print("1. Calculate")
        print("2. Clear Screen")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /): ")
                num2 = float(input("Enter second number: "))

                result = calculate(num1, operator, num2)
                print("Result:", result)

            except ValueError:
                print("Error: Invalid number input")

        elif choice == '2':
            print("\n" * 50)         # simple clear

        elif choice == '3':
            print("Goodbye!")
            break

        else:
            print("Invalid choice")

main()