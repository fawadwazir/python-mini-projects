
def greet():
    print("WELCOME TO PYTHON")

greet()

def greet_user(name):
    print (f"Hello {name}! welcome to python")

greet_user("Fawad")

def add(a, b):
    print(f"the sum is {a+b}!")

add(5,4)

def multiply(c, d):
    return c * d

result= multiply(5, 4)
print(f"the result is:", result)



# Basic Maths Quiz Game
import random

# Step 1: define basic maths function
def generate_question():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    else:
        answer = num1 * num2

    return f"{num1} {operator} {num2}", answer

# Step 2: Main quiz game function
def math_quiz():
    score = 0
    rounds = 5

    print("\n------- Welcome to Math Quiz Game -----")
    print("You are doing math quiz game so you should provide correct answer")

    for i in range(rounds):
        question, correct_answer = generate_question()
        print(f"\nQuestion {i+1}: {question}")
        user_answer = int(input("Your answer: "))

        if user_answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {correct_answer}")

    print("\n---- Game Over ----")
    print(f"Your final score is {score}/{rounds}")

    if score == rounds:
        print("Congratulations! You got all questions correct")
    elif score >= rounds // 2:
        print("You did a great job")
    else:
        print("Keep practicing, you can do better next time")

# Step 3: run the quiz game
math_quiz()