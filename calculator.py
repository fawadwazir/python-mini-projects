# Simple Calculator

#Step1 = Get user input of two numbers
num1= float(input("Enter first number"))
num2= float(input("Enter second number"))
#Step2= Perform Arithmetic operation
addition= num1+num2
substraction= num1-num2
multiplication= num1 * num2
division= num1 / num2 if num2 !=0 else "can not divide by zero" 

#step3= Display menu
print("\n------choose an operation-----")
print("1. Addition")
print("2. Substraction")
print("3. Multiplication")
print("4. Division")
print("5. modulus")
print("6. Exponent")
print("7. Floor Division")
#step4= Get user choice
choice= input("Enter your choice (1 -7):")

#step5= Dictionary
operations = {
    "1": "Addition",
    "2": "Subtraction",
    "3": "Multiplication",
    "4": "Division",
    "5": "Modulus",
    "6": "Exponent",
    "7": "Floor Division"
}

#step6= Perform selected operation
if choice == "1":
    print(f"{num1} + {num2} = {addition}")
elif choice == "2":
 print(f"{num1} - {num2} = {substraction}")
elif choice == "3":
 print(f"{num1} * {num2} = {multiplication}")
elif choice == "4":
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("Cannot divide by zero")
elif choice == "5":
    if num2 != 0:
        print(f"{num1} % {num2} = {num1 % num2}")
    else:
        print("Error: Cannot perform modulus by zero.")
elif choice == "6":
    print(f"{num1} ** {num2} = {num1 ** num2}")

elif choice == "7":
    if num2 != 0:
        print(f"{num1} // {num2} = {num1 // num2}")
    else:
        print("Error: Cannot perform floor division by zero.")
else:
     print("invalid")