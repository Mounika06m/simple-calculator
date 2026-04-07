from calculator import add, subtract, multiply, divide, clear

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def get_operator():
    valid_ops = ['+', '-', '*', '/']
    while True:
        op = input("Enter operator (+, -, *, /): ").strip()
        if op in valid_ops:
            return op
        print("Invalid operator! Choose from +, -, *, /")

def calculate(num1, operator, num2):
    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)

def show_menu():
    print("\n========== SIMPLE CALCULATOR ==========")
    print("  1. Perform a calculation")
    print("  2. Clear (reset to 0)")
    print("  3. Exit")
    print("=======================================")

def main():
    print("Welcome to Simple Calculator!")
    while True:
        show_menu()
        choice = input("Choose an option (1/2/3): ").strip()
        if choice == '1':
            num1 = get_number("Enter first number: ")
            operator = get_operator()
            num2 = get_number("Enter second number: ")
            try:
                result = calculate(num1, operator, num2)
                print(f"\nResult: {num1} {operator} {num2} = {result}")
            except ValueError as e:
                print(f"\n{e}")
        elif choice == '2':
            current_value = clear()
            print(f"Value cleared! Current value = {current_value}")
        elif choice == '3':
            print("Goodbye! Thanks for using Simple Calculator.")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()