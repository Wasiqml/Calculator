import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "❌ Error: Division by zero"
    return x / y

def power(x, y):
    return x ** y

def square_root(x):
    return math.sqrt(x)

def factorial(x):
    if x < 0:
        return "❌ Error: Factorial of negative number"
    return math.factorial(x)

def main():
    print("🔢 Simple Calculator")
    print("Choose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power (x^y)")
    print("6. Square Root")
    print("7. Factorial")

    choice = input("Enter choice (1-7): ")

    if choice in ["1", "2", "3", "4", "5"]:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", add(x, y))
        elif choice == "2":
            print("Result:", subtract(x, y))
        elif choice == "3":
            print("Result:", multiply(x, y))
        elif choice == "4":
            print("Result:", divide(x, y))
        elif choice == "5":
            print("Result:", power(x, y))

    elif choice == "6":
        x = float(input("Enter number: "))
        print("Result:", square_root(x))

    elif choice == "7":
        x = int(input("Enter integer: "))
        print("Result:", factorial(x))

    else:
        print("❌ Invalid input")

if __name__ == "__main__":
    main()
