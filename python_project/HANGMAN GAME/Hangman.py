import random
from word import words
import string


def get_valid_word(x):
    word = random.choice(x)  # randomly choice words from word.py

    while '-' in word or ' ' in word:
        word = random.choice(word)

    return word.upper()


def hangman():
    word = get_valid_word(words)
    word_latter = set(word)
    alphabet = set(string.ascii_uppercase)
    used_latter = set()  # what used has guessed

    lives = 10
    # getting user inputs
    while len(word_latter) > 0 and lives >0:
        # latter used
        # ' '.join(['a','b','af']) = 'a ab af'
        print('You Have', lives, "Lives left and  you have used  these latter's : ", ' '.join(used_latter))

        # what current word is (is w _ rd)
        word_list = [latter if latter in used_latter else '-' for latter in word]
        print("Current Word :", ' '.join(word_list))

        user_latter = input('guess a latter :').upper()

        if user_latter in alphabet - used_latter:
            used_latter.add(user_latter)
            if user_latter in word_latter:
                word_latter.remove(user_latter)
            else:
                lives = lives - 1
                print("this word is not in actual word")

        elif user_latter in used_latter:
            print("you already used this latter please try again. ")

        else:
            print("Invalid character please try again")

    #  gets here when len(word_latter) == 0 or when lives == 0
    if lives == 0:
        print("you died, Sorry the word is ".capitalize(),word)
    else:
        print("you guessed the word".capitalize(), word,"!!!")

hangman()

