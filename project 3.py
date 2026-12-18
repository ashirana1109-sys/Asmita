# number guessing game

import random
print(" number gueesing game")
secret_number=random.randint(1,100)
attempts=0
while True:
    guess=int(input("enter a number (1-100)"))
    attempts+=1
    if guess < secret_number:
        print("too low ! try again later")
    elif guess >secret_number:
        print("too high !,try again later")
    else:
        print("congratulation")
        print("total attempts",attempts)
        break