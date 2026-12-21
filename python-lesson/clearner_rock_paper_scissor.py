# rock paper scissors
# basic how to 
# # 
# Another Cleaner RPS Solution

# Another Cleaner RPS Solution

# Here's another potential solution that '
# 'is much shorter.  Rather than individually checking'
# ' for the conditions that lead to a player2 win, '
# 'they're all lumped together using the else :

p1 = input("Player 1 : rock paer, or scissors ")
p2 = input("Player 2: roock , paper sciesors")

if p1 == p2:
    print("Draw")
elif p1 == "rock" and p2 == "scissors":
    print("p1 wins")
elif p1 == "paper" and p2 == "rock":
    print("p1 wins")
elif p1 == "scissors" and p2 == "paper":
    print("p1 wins")

else:
    print("p2 wins")
