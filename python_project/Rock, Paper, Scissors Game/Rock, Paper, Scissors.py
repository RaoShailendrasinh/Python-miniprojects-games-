import random


def play():
    user = input("What's your choice ? (R) for rock , (P)for paper, (S) for scissors : ")
    computer = random.choice(['r', 'p', 's'])

    if user == computer:
        return "this match is tie"

    if is_win(user, computer):
        return "you win !!"

    return "you loss! , Better luck next time."


def is_win(player, opponent):
    # return ture if user win
    # r>s, s>p, p>r

    if ((player == 'r' and opponent == 's') or (player == 's' and opponent == 'p') or (
            player == 'p' and opponent == 'r')):
        return True
print(play())