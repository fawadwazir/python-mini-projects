name= input ("enter your name:")
print(f"hello ,{name}")

num1= input("Enter a number:")
num1= int(num1)
print(f"Numbered doubled: {num1 * 2}")

num1= input("Enter a number:")
num1= float(num1)
print(f"Numbered doubled: {num1 * 2}")

num1=int(input("Enter first number"))
num2=int(input("Enter second number"))
result=num1+num2
print(f"The sum of {num1} and{num2} is{result}")

a=50
b=20
print(f"addition: {a+b}")
print(f"substraction: {a-b}")
print(f"multipilication: {a * b}")
print(f"division: {a/b}")
print(f"floor division: {a//b}")
print(f"modulus: {a%b}")
print(f"exponentiation: {a ** b}")





# Simple Calculator
#Step1 = Get user input of two numbers
num1= float(input("Enter first number"))
num2= float(input("Enter second number"))
#Step2= Perform Arithmetic operation
addition= num1+num2
substraction= num1-num2
multiplication= num1 * num2
division= num1 / num2 if num2 !=0 else "can not divide by zero" 
#Step3= Display the results
print ("\n-----------calculator result----------")
print(f"addition: {num1}+{num2}={addition}")   
print(f"addition: {num1}-{num2}={substraction}")   
print(f"addition: {num1} * {num2}={multiplication}")   
print(f"addition: {num1}/{num2}={division}")       