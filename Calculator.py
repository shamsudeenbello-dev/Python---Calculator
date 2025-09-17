import math

# ==============================
# Function definitions
# ==============================

def add(x, y): 
    return x + y

def subtract(x, y): 
    return x - y

def multiply(x, y): 
    return x * y

def divide(x, y): 
    return "Undefined" if y == 0 else x / y

def sqrrt(x): 
    return math.sqrt(x)


# ==============================
# Main program
# ==============================

def main():
    print("===== Simple Calculator =====\n")

    user_name = input("Please enter your name to begin: ")
    print(f"\n\nWelcome {user_name}!\n\n")

    valid_ops = ["+", "-", "*", "/", "√"]

    while True:
        print("Choose operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Square root (√)")
        print("Type 'End' to quit.\n")

        op = input("Enter your choice (+, -, *, /, √,End): ")

        # Exit option
        if op == "End":
            print(f"\nThanks for your time, {user_name}! Have a great day!")
            break

        # Validate operator
        if op not in valid_ops:
            print("Operator is invalid.\n Please Input A Valid Operator Or End The Program.\n")
            continue

        try:
            # Square root only needs one number as input
            if op == "√":
                x = float(input("Enter number: "))
                result = sqrrt(x)

            else:
                x = float(input("Enter first number: "))
                y = float(input("Enter second number: "))

                if op == "+":
                    result = add(x, y)
                elif op == "-":
                    result = subtract(x, y)
                elif op == "*":
                    result = multiply(x, y)
                elif op == "/":
                    result = divide(x, y)

            print(f"✓Result: {result}\n")

#Shows Error Message For Wrong Type Of Input
        except ValueError:
            print("Invalid input! Please enter a number.\n")
        except Exception as e:
            print(f"Unexpected error: {e}\n")


if __name__ == "__main__":
    main()