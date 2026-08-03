for i in range(1, 6):
    print(i)

for i in range(5):
    print("Learning Python")


count = 1
while count <= 5:
    print(count)
    count += 1


import time
print("Hello")
time.sleep(1)

print("Welcome")
time.sleep(1)

print("Learning Python")



# Countdown timer
import time

# Get total seconds
total_seconds = int(input("Enter countdown time in seconds: "))

while total_seconds > 0:
    minutes = total_seconds // 60
    seconds = total_seconds % 60

    print(f"{minutes:02d}:{seconds:02d}")

    time.sleep(1)
    total_seconds -= 1

print("⏰ Time's Up!")