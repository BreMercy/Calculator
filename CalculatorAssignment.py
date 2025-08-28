def calculator():
    """
    A simple Python program that acts as a basic calculator.
    """
    print("Welcome to the basic calculator program!")
    print("Please enter two numbers and an operation (+, -, *, /).")

    try:
        # Get the first number from the user
        num1 = float(input("Enter the first number: "))
        
        # Get the second number from the user
        num2 = float(input("Enter the second number: "))
        
        # Get the operation from the user
        operation = input("Enter the operation (+, -, *, /): ")
        
        result = 0
        
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero is not allowed.")
                return  # Exit the function if division by zero occurs
        else:
            print("Error: Invalid operation. Please use +, -, *, or /.")
            return # Exit the function for an invalid operation
            
        # Print the result in the specified format
        print(f"{num1} {operation} {num2} = {result}")

    except ValueError:
        print("Error: Invalid input. Please enter valid numbers.")

# Run the calculator program
calculator()