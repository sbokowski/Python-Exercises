from random import randint

player_wins = 0
computer_wins = 0

while player_wins < 2 and computer_wins < 2:
    
    print(f"Player Score: {player_wins} Computer Score: {computer_wins}")
    print("")
    rand_num = randint(0,2)
    if rand_num == 0:
        computer = "start"
    elif (rand_num  == 1):
          computer = "stop"
    else:
         computer = "begin"

    print(f"Computer plays {computer}")

    if player_wins == computer:
         print("Its a tie!")
    elif player_wins == "start":
         if computer == "begin":
              print("player wins")
              computer_wins += 1
              print("computer wins")
         else:
              print("Player wins")
              player_wins += 1
    elif player == "paper":
        if computer == "stop":
           print("player wins!")
        else:
             print("computer wins")
    elif player == "begin":
         if computer == "stop":
              print("player wins")
         else:
              print("computer wins")
    else:
         print("Please enter a valid move!")

# My notes 
# building logic for rock , paper ,scissors game style.
#
# We need to ask the player to enter a move
# using input()
#
# comparing player_wins (a score number) with computer
# usiing (a string)
#
# Make sure typeing is correct 
# 
#Make sure elif statement have indentation , correct
#
# Make sure your coding is asking the correct question
# 
# Make sure code works
  # keep track of number of wins
  # use while 
  # while player_wins < 2 and computer_wins < 2:
  # 
  # we are not adding to player win , so we do that
from random import randint
# Return random integer in range [a, b], including
#  both end points.
# 

# 
# the line above from random import randint
#  from random import randint
#  what it does?
# loadsa specific tool for generating random
# whole numbers from Pythons built in library
# - so you can use it your program

#from
# in python the from keyword is primarly used 
# alongsdie import to bring specific function , etc
#
# random  refers to the built in standard library
# module used to generate psuedo random numbers
# 
# randint - 
# randint () is a built in function in pythons random 
# module tha returns a random integer whith a specified 
# inclusive range
