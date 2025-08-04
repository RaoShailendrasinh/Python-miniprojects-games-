

import random

def computer_guess(x):
    low = 1
    high = x
    feedback = ''

    while feedback != 'c':
        if low != high:
            guess = random.randint(low , high)
        else :
            guess = low
        feedback = input(f"Is {guess} too high (H), too low (L), currect (C)??".lower())

        if feedback == 'h':
            high = guess - 1
            print(f"youe gurss is too high".capitalize())

        elif feedback == 'l':
            low = guess + 1
            print(f"youe gurss is too low".capitalize())

    print(f"yey! your guess is right and the guess is {guess}")

computer_guess(1000)