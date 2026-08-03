"""
Day 14: Random Password Generator Using Libraries and Modules
Topics covered:
1. What are Modules and libraries
2. Importing libraries
3. Built-in Python Libraries
4. Creating and using custom modules
5. Mini-project: Random password generator
"""

# How to import and use modules and libraries
import math
print(math.sqrt(16))

import random
print(random.randint(1, 10))

# We can also import a specific module from a library
from random import choices
fruits = ["Apple", "Banana", "cherry"]
print(choices(fruits))

# How to use aliases
import random as rnd
print(rnd.randint(1, 5))

# Built-in Python libraries
"""
1. OS
2. Random
3. datetime
4. math
and many more...
"""

# Generate a random password
import random
password = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz1234567890', k=8))
print(password)

# Creating and using custom modules
"""
Let's say we make a new file in the folder named as greetings.py
and in that we make a function that takes name as an input and
returns a string saying Hello with the name we gave as input
"""
import greetings
print(greetings.say_hello('Fawad'))

# ----- Mini-project: Random Password Generator -----
"""
Generates Password of customizable length,
Which would include Uppercase, Lowercase,
numbers, and special characters. And ensure
secure and unique passwords
"""

# Import the important libraries
import random, string

# Step 1: Defining a password generation function
def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4 characters")

    # Character sets for the password
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special_chars = string.punctuation

    # Ensure at least one of each character type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Fill in the remaining length with random choices of all sets
    all_chars = uppercase + lowercase + digits + special_chars
    password += random.choices(all_chars, k=length - 4)

    # Shuffle the password to make it more random
    random.shuffle(password)

    # Convert the list into a string and return
    return ''.join(password)

# Step 2: User Interaction
try:
    length = int(input("Enter the desired password length (minimum 4): "))
    password = generate_password(length)
    print("Generated Password: ", password)
except ValueError as e:
    print(e)