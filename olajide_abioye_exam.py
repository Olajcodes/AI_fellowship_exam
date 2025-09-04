#  Question 1: A program that works as a basic Calculator

def add(num1, num2):        # Function to perform Addition
    return num1 + num2

def sub(num1, num2):           # Function to perform Subtraction
    return num1 - num2

def mul(num1, num2):        # Function to perform Multiplication
    return num1 * num2

def div(num1, num2):        # Function to perform Division
    return num1 / num2

while True:         # This is make the user perform operations continuosly unless stated otherwise
    try:        # Input and error handling
        operation_choice = input("Choose operation (+, -, *, /) or 'exit' to quit: ").lower().strip()
        
        if operation_choice == "exit":
            print("\nExicting calculator... Goodbye!")
            break
        
        elif operation_choice == "+":
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print(f"Result: {add(num1, num2)}\n")

        elif operation_choice == "-":
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"Result: {sub(num1, num2)}\n")

        elif operation_choice == "*":
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"Result: {mul(num1, num2)}\n")

        elif operation_choice == "/":
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero\n")
            else:
                print(f"Result: {div(num1, num2)}\n")

        else:
            print("Invalid option. Try again!")

    except ZeroDivisionError as e:
        print(f"Error: {e}")

    except ValueError:
        print("Only accept numbers.")

    except Exception as e:
        print(f"Error: {e}")






# Question 2: Complete the missing parts of a program
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break       # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")






# Question 3: A program asking user's age repeatedly and check if they are allowed to vote or not (18+)
while True:
    age = input("Enter your age (or type exit to quit): ")
    
    try:
        if age == 'exit':
            print("Goodbye!")
            break
        elif int(age) >= 18:
            print("You can vote")
            # raise ValueError
            else:
                print("You cannot vote")
    except ValueError:
        print("Invalid input. Please enter a number.")


