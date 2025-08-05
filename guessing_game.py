import random 

lowest_num = 1
highest_num= 100


answer = random.randint(lowest_num, highest_num)
guesses = 0

print("WELCOME TO THE NUMBER GUESSING GAME!!")
is_running = True
while is_running:
    try:
        guess = int(input("Enter your guess: "))
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print(f"Invalid guess. Please enter a number between {lowest_num} and {highest_num} ")

        elif guess < answer:
            print("too low")

        elif guess > answer: 
            print("too high")

        else: 
            print("FINALLY CORRECT ANSWER!!")
            print(f"Number of attempts: {guesses}")
            is_running = False

    except ValueError:
        print(f"Invalid guess. Please enter a number between {lowest_num} and {highest_num} ")


