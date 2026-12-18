# calculater

def add(a,b):
    return a+b


def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a/b

def power(a,b):
    return a**b

def modulus(a,b):
    if b == 0:
        raise ValueError("Cannot perform modulus with zero.")
    return a % b

def floor_division(a,b):
    if b == 0:
        raise ValueError("Cannot perform floor division by zero.")
    return a // b



while True:
    print("slect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Modulus")
    print("7. Floor Division")
    print("8. Exit")

    choice = input("Enter choice (1-8): ")
    if choice == "8":
        print("Exiting the calculator. Goodbye!")
        break
    if choice  not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid input. Please enter a number between 1 and 8.")
        continue

    try:
        num1=float(input("Enter first number: "))
        num2=float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        continue

    if choice == "1":
        print("result",add(num1,num2))
    elif choice == "2":
        print("result",subtract(num1,num2))
    elif choice == "3":
        print("result",multiply(num1,num2))
    elif choice == "4":
        print("result",divide(num1,num2))
    elif choice == "5":
        print("result",power(num1,num2))
    elif choice == "6":
        print("result",modulus(num1,num2))
    elif choice == "7":
        print("result",floor_division(num1,num2))