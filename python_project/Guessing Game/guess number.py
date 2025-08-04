import random

def guess(x):
    random_number = random.randint(1,x)
    guess = 0

    while guess != random_number:
        guess = int(input(f"Guess the number between 1 to {x} "))
        if guess < random_number:
            print(f"your guess is too low ")
        elif guess > random_number:
            print(f"your guess is too high")

    print(f"yey ! you guess right and the number is {random_number}")

guess(10)






