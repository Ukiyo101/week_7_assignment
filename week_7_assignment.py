#Q-1
while True:
    age = int(input("Enter your age: "))
    if age < 18:
        print("You are a minor")
    elif age < 60 and age >= 18:
        print("You are an adult")
    elif age >= 60:
        print("You are a senior citizen")
    user_input = input("Do you want to continue? ")
    if user_input == "no":
        break



#Q-2
vehicle = input("Enter your vehicle: ").lower()

while vehicle != "bus":
    print("Waiting")
    vehicle = input("Enter your vehicle: ").lower()
else:
    print("finally the wait is over")



#Q-3
Ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
content_rating = {}

i = 0
while i in range(len(Ratings)):
    content_rating[Ratings[i]] = content_rating.get(Ratings[i],0) + 1
    i += 1
print(content_rating)



#Q-4
import random
number = 0
counter = 0
rand = random.randint(1, 10)

while number != rand:
    number = int(input("Guess the number: "))
    counter += 1
    if rand < number:
        print("The number is smaller than your number")
    elif rand > number:
        print("The number is greater than your number")
else:
    print("------Correct guess!-------")
    print(f"--- Your attempts: {counter} ---")



#Q-5
Uname = "admin"
pword = "1234"

attempt = 0 

username = input("Enter your username: ")
password = input("Enter your password: ")

while Uname != username and password != pword:
    attempt += 1
    if attempt < 3:
        print("Invalid credentials, try again")
        print(f"Your have {3-attempt} attempts left ")
        username = input("Enter your username: ")
        password = input("Enter your password: ")
    else:
        print("Too many failed attempts")
        break
else:
    print("Login successful")



#Q-6
random_number1 = random.randint(1,30)
random_number2 = random.randint(1,30)

print(f"Your first number is {random_number1}")
print(f"Your second number is {random_number2}")
answer = int(input("Enter their multiplication: "))
enter = ""

while enter != "exit":
    if answer == (random_number1*random_number2):
        print("Correct!")
        enter = input("Type 'stop' if you want to stop: ").lower()
        if enter == "stop":
            break
        else:
            random_number1 = random.randint(1,30)
            random_number2 = random.randint(1,30)

            print(f"Your first number is {random_number1}")
            print(f"Your second number is {random_number2}")

            answer = int(input("Enter their multiplication: "))
    else:
        print("Incorrect, Try again!")
        enter = input("Type 'stop' if you want to stop: ").lower()
        if enter == "stop":
            break
        else:
            answer = int(input("Enter their multiplication: "))




#Q-7
count = 0

while count < 3:
    name = input("Enter a name: ")

    if name.lower() == "good luck":
        count += 1

        if count == 3:
            print("You typed good luck three times.")
        else:
            print(f"You typed the same word {count} time(s).")



#Q-8
random_number = random.randint(1,50)
counter = 0

while counter < 7:
    counter += 1
    answer = int(input("Guess the number: "))
    if answer == random_number:
        print("Correct!")
        break
    elif counter == 7:
        continue
    else:
        print(f"Wrong! Try again! Your have {7-counter} attempts left!")
else:
    print("Out of tries!")



#Q-9
current_floor = 1

print("=" * 35)
print("   🛗  Welcome to the Elevator!")
print("=" * 35)
print("  Enter 0 at any time to exit.\n")
print(f"  Elevator starts on Floor {current_floor}.")
print("-" * 35)

while True:
    try:
        target = int(input(f"\nYou are on Floor {current_floor}. Enter destination floor: "))
    except ValueError:
        print("Invalid input. Please enter a floor number.")
        continue

    if target == 0:
        print("\nThank you for using the elevator. Goodbye!")
        break
    elif target < 0:
        print("Invalid floor. Please enter a floor number greater than 0.")
    elif target == current_floor:
        print(f"You are already on Floor {current_floor}!")
    elif target > current_floor:
        print(f"Going up... Floor {current_floor} → Floor {target}")
        current_floor = target
        print(f"Arrived at Floor {current_floor}.")
    else:
        print(f"Going down... Floor {current_floor} → Floor {target}")
        current_floor = target
        print(f"Arrived at Floor {current_floor}.")




#Q-10
player1_score = 0
player2_score = 0

wins_against = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

valid_choices = ["rock", "paper", "scissors"]

print("=== Rock, Paper, Scissors ===")
print("First to 5 points wins!\n")

while True:
    while True:
        p1 = input("Player 1, enter your choice (rock, paper, scissors): ").lower()
        if p1 in valid_choices:
            break
        print("Invalid choice. Please enter rock, paper, or scissors.")

    while True:
        p2 = input("Player 2, enter your choice (rock, paper, scissors): ").lower()
        if p2 in valid_choices:
            break
        print("Invalid choice. Please enter rock, paper, or scissors.")

    print(f"\nPlayer 1 chose: {p1}  |  Player 2 chose: {p2}")

    if p1 == p2:
        print("It's a tie!")
    elif wins_against[p1] == p2:
        player1_score += 1
        print("Player 1 wins this round!")
    else:
        player2_score += 1
        print("Player 2 wins this round!")

    print(f"Score --> Player 1: {player1_score}  |  Player 2: {player2_score}\n")

    if player1_score == 5:
        print("🎉 Player 1 won the game!")
        break
    elif player2_score == 5:
        print("🎉 Player 2 won the game!")
        break



#Q-11
print("=" * 20)
print("Problem 11")
print("=" * 20)

i = 1
j = 49

while i < j:
    print(f"{i} - {j}")
    i += 1
    j -= 1



#Q-12
print("\n" + "=" * 20)
print("Problem 12")
print("=" * 20)

n = int(input("Enter a number: "))

total = 0
i = 1

while i <= n:
    total += i
    i += 1

print(f"Sum of all numbers from 1 to {n} = {total}")



#Q-13
print("\n" + "=" * 20)
print("Problem 13")
print("=" * 20)

letter = 65         

while letter <= 90: 
    print(chr(letter), end=" ")
    letter += 1

print()           



#Q-14
print("\n" + "=" * 20)
print("Problem 14")
print("=" * 20)

numbers = [2, 40, 21, 31, 10, 7, 5]
below_20 = []

i = 0
while i < len(numbers):
    if numbers[i] < 20:
        below_20.append(numbers[i])
    i += 1

print("Original list :", numbers)
print("Numbers below 20:", below_20)