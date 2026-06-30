print("=" * 40)
print("SMART CALCULATOR")
print("=" * 40)

while True:
    print("1.Addition")
    print("2.Subtration")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Power")
    print("7.Exit")

    choice=input("\nEnter your choice: ")

    if choice in ["1","2","3","4","5","6"]:
        try:
            num1=float(input("Enter first number: "))
            num2=float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid number")
            continue

    if choice=="7":
        print("Thank you for using Smart Calculaltor.")
        break

    if choice=="1":
        print("\nAddition Operaation")
        result=num1+num2
        print(f"Result={result}")

    elif choice=="2":
        print("\nSubtraction Operation")
        result=num1-num2
        print(f"Result={result}")

    elif choice=="3":
        print("\nMultiplication Operation")
        result=num1*num2
        print(f"Result={result}")

    elif choice=="4":
        print("\nDivision Operation")
        if num2==0:
            print("Division by zero is not allowed.")
        else:
            result=num1/num2
            print(f"Result={result}")

    elif choice=="5":
        print("\nModulus Operation")
        result=num1%num2
        print(f"Result={result}")
    
    elif choice=="6":
        print("\nPower Operation")
        result=num1**num2
        print(f"Result={result}")

    else:
        print("Invalid choice Please try again.")