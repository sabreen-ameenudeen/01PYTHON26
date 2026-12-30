while True:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /, quit): ")

    if operation == "quit":
        print("Calculator closed. Thank you!")
        break

    elif operation == "+":
        result = num1 + num2
        print("Result:", result)

    elif operation == "-":
        result = num1 - num2
        print("Result:", result)

    elif operation == "*":
        result = num1 * num2
        print("Result:", result)

    elif operation == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero")
        else:
            result = num1 / num2
            print("Result:", result)

    else:
        print("Error: Unknown operation")