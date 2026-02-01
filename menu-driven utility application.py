def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Division by zero is not allowed"
    return a / b


def even_or_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


while True:
    print("\n--- Menu Driven Utility Application ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Even or Odd")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice in [1, 2, 3, 4]:
        x = int(input("Enter first number: "))
        y = int(input("Enter second number: "))

        if choice == 1:
            print("Result:", add(x, y))

        elif choice == 2:
            print("Result:", subtract(x, y))

        elif choice == 3:
            print("Result:", multiply(x, y))

        elif choice == 4:
            print("Result:", divide(x, y))

    elif choice == 5:
        n = int(input("Enter a number: "))
        print("Number is:", even_or_odd(n))

    elif choice == 6:
        print("Thank you! Exiting program 👋")
        break

    else:
        print("Invalid choice! Please try again.")
