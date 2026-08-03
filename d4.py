# Day 4 Number Comparisson Tool

a= 2
if a>20 :
   print(" the is greater than 20")
elif a==4:
   print("the number equal to 4")
else:
    print("the number is less than 20")



b= 14
d= 20
if b>5 and d>7:
  print("both condition are true")
else:
   print("one condition is false")
   
b= 14
d= 20
if b>5 or d>7:
  print("either one of them is true")
else:
   print("both ondition is false")
   
e= 4
if e>20 :
   print(" the is greater than 20")
elif e==4:
   print("the number equal to 4")
elif e==5:
    print("the number equal to 5")
else:
    print("the number is less than 20")



#Number comparisson Tool 1

#step 1= Get user input for two numbers
num1= float(input("Enter the first Number"))
num2= float(input("Enter the second Number"))

#step2= compae two numbers
print("\n--------Comparisson Result-----")

if num1==num2:
   print(f"both are equal: {num1}")
elif num1>num2:
   print(f"{num1} is greater than {num2}")
else:
   print (f"{num1} is less than {num2}")

   #step3= Check if any number is zero
   if num1==0 or num2==0:
      print("\n at least one number is zero")
   else:
      print ("\n non of them is zero")






      # Number Comparison Tool 2

# Step 1: Get user input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Step 2: Display menu
print("\n------ Number Comparison Tool ------")
print("1. Greater Than")
print("2. Less Than")
print("3. Equal To")
print("4. Not Equal To")
print("5. Greater Than or Equal To")
print("6. Less Than or Equal To")

# Step 3: Get user's choice
choice = input("Enter your choice (1-6): ").strip()

# Step 4: Perform comparison
if choice == "1":
    print(num1 > num2)

elif choice == "2":
    print(num1 < num2)

elif choice == "3":
    print(num1 == num2)

elif choice == "4":
    print(num1 != num2)

elif choice == "5":
    print(num1 >= num2)

elif choice == "6":
    print(num1 <= num2)

else:
    print("Invalid choice!")