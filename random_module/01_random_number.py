# handle user guesses
#   if they guess correct, tell them they won
#     otherwise tell them if they are too high or too low

# BONUS - let player play again if they want!


import random

random_number = random.randint(55, 75)

guess = int(input("Pick a number from 55 to 75: "))

if guess == random_number:
    print("You got it!")

elif guess > random_number:
    print("Too high, try again.")

else:
    print("Too low! Try again.")


# we are very close , see three errors in your 
# code,  find and fix th-
# error in random  random.randint ,
# note: typing error , problem with a space in code , spacing matters
# 
