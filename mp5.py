word = "PYTHON"
for ch in word:
    print(ch)

text = input("Enter a string: ")
vowels = "AEIOUaeiou"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(f"Number of vowels in the given string: {count}")

text = input("Enter a string: ")
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text 
print("Reversed string:", reversed_text)

for num in range(1, 21):
    print(num)

for a in range(2, 51, 2):  
    print(a)

for num in range(10, 0, -1):
    print(num)

while True:
    number = int(input("Enter a number (0 to stop): "))
    if number == 0:
        print("Loop stopped. You entered 0.")
        break  
    print(f"You entered: {number}")

for num in range(1, 51):
    if num % 5 == 0:
        continue  
    print(num)

for num in range(1, 11):
    if num == 5:
        pass 
    else:
        print(num)

for num in range(1, 11):
    print(num)
else:
    print("Loop finished successfully")

for index, char in enumerate("HELLO"):
    print(f"Index {index}: {char}")

for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print("-" * 15)

sentence = input("Enter a sentence: ")
words = sentence.split()
for index, word in enumerate(words, start=1):
    print(f"Word {index}: {word}")

    
while True:
    print("Hello, World!")
    break

import time
start_time = time.time()
while True:
    print("Hello, World!")
    if time.time() - start_time > 5:  # stop after 5 seconds
        break

while True:
    text = input("Enter something ('exit' to stop): ")
    if text.lower() == "exit":
        print("Goodbye!")
        break
    print("You entered:", text)

num = 1
while num <= 20:
    num += 1
    if num % 2 != 0:
        continue
    print(num)

while True:
    number = int(input("Enter a number: "))
    if number < 0:
        print("Negative numbers not allowed. Try again.")
        continue
    print(f"You entered a positive number: {number}")
    break

num = 1
while num <= 30:
    if num % 3 == 0:
        num += 1
        continue
    print(num)
    num += 1

import random
secret = random.randint(1, 10)
while True:
    guess = int(input("Guess a number between 1 and 10: "))
    if guess == secret:
        print("Correct! You guessed it!")
        break
    else:
        print("Try again!")

correct_password = "python123"
while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted.")
        break
    else:
        print("Wrong password. Try again.")

correct_pin = "4321"
attempts = 3
while attempts > 0:
    pin = input("Enter your 4-digit PIN: ")
    if pin == correct_pin:
        print("✅ Access granted.")
        break
    else:
        attempts -= 1
        print(f"Incorrect PIN. Attempts left: {attempts}")
else:
    print(" Account Locked.")

for i in range(10):
    pass  # Placeholder for future code

for i in range(5):
    # TODO: Add logic here later
    pass
print("Loop executed successfully, but no action yet.")

num = 1
while num <= 5:
    print(num)
    num += 1
else:
    print("Loop completed successfully")

count = 0
found = False

while count < 5:  # give user 5 chances
    word = input("Enter a word: ")
    if word == "Python":
        print("You entered 'Python'! Loop stopped.")
        found = True
        break
    count += 1
else:
    print("You never entered 'Python'!")