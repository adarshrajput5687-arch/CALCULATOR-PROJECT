print("------------------------")
print(" 📲 PYTHON CALCULATOR")
print("------------------------")



while True:
    print("\nAvailabe operations")
    print("+ Addition")
    print("- Subtraction")
    print("/ Division")
    print("% Modulus")
    print("** Expponent(Power)")
    print("sqrt Square Root")

    operator=input("\nEnter operator(+,-,*,/,%,**,sqrt):")

    if operator=="sqrt":
        num=float(input("Enter a number: "))
        result=num**0.5
        print(f"✅Square root of {num}={result}")

    else:
        num1=float(input('Enter first number:'))
        num2=float(input("Enter second number:"))

        if operator=="+":
            result=num1+num2
        elif operator=="-":
            result=num1-num2
        elif operator=="*":
            result=num1*num2
        elif operator=="/":
            if num2==0:
                print("Division by zero is not allowed!")
                continue
            result=num1/num2
        elif operator=="%":
            result=num1%num2
        elif operator=="**":
            result=num1**num2
        else:
            print("❌ Invalid operator!")
            continue

        print(f"Result: {num1} {operator} {num2}={result}")

    choice=input("\nDo you want to calculate again? (yes/no):").lower()
    if choice!="yes":
        print("\n 🙏Thank you for using Python Calculator! Keep Learning")
        break











































