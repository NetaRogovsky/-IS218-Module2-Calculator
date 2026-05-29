from app.operations import addition, subtraction, multiplication, division

def calculator():
    """Basic REPL calculator that performs addition, subtraction, multiplication, and division."""
    
    print("Welcome to the calculator REPL! Type 'exit' to quit")
    
    while True:
        user_input = input("Enter an operation (add, subtract, multiply, divide) and two numbers, or 'exit' to quit: ")

        if user_input.lower() == "exit":
            print("Exiting calculator...")