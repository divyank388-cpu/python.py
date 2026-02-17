def calculator ():
    a=int(input("Enter the first number: "))
    b=int(input("Enter the second number: "))
    operator=input("Enter the operator (+, -, *, /): ")
    if operator == "+":
        print(f"{a} + {b} = {a + b}")
    elif operator == "-":
        print(f"{a} - {b} = {a - b}")
    elif operator == "*":
        print(f"{a} * {b} = {a * b}")
    elif operator == "/":
        if b != 0:
            print(f"{a} / {b} = {a / b}")
        else:
            print("Error: Division by zero is not allowed.")

calculator()
a = input("Do you want to do more calultions? (yes/no): ")
while a.lower() == "yes":
    calculator()
    a = input("Do you want to do more calultions? (yes/no): ")

print("Thank you for using the calculator!")