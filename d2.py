# Storing name in variable
name="fawad"

# Storing age in variale
age= 21

# string
name= "fawad"

#integar
age=21

# float
height=5.5

# boolean
is_student= False
print (type(name))
print(type(age))
print(type(height))
print(type(is_student))

age="21"
myage= int(age)
print (myage+6)

name="fawad"
print("hello ,"+ name + "!")
print ("hello my friend {}!".format(name))






# personalized greeting parogram
# step 1= user detail
name = input ("whats your name")
age = int(input ("what is your age"))
colour= input ("what is your favourite colour?")

#step2=Generate a personalized greeting message
print ("/------ Personalized greeting-----")
print(f"hello , {name}!")
print(f"you are {age} old and {colour} is beautiful colour")
print (f"now you are ready to start your python adventure")
