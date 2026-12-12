# add a loop to code
from random import randint
# note about code
# 
for time in range(3):
    print("Start.. ")
    print("Stop..")
    print("Begin..")

    player = input("Player ,maek your move:").lower()
    rand_num = randint(0,2)
    if rand_num == 0:
        computer = "start"
    elif rand_num == 1:
          computer = "stop"
    else:
         computer = "begin"

    print(f"Computer plays {computer}")

    if player == computer:
         print("Its a tie!")
    elif player == "start":
         if computer == "begin":
              print("player wins")
         else:
              print("computer wins")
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
