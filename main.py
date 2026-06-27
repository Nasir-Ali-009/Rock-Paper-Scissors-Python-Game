import random

'''
1  -> Rock
-1 -> Paper
0  -> Scissors
'''

computer = random.choice([-1, 0, 1])

youstr = input("Enter your choice (r for Rock, p for Paper, s for Scissors): ").lower()

youDict = {"r": 1, "p": -1, "s": 0}
reverseDict = {1: "Rock", -1: "Paper", 0: "Scissors"}

# Check for invalid input
if youstr not in youDict:
    print("Invalid choice! Please enter r, p, or s.")
    exit()

you = youDict[youstr]

print(f"\nYou chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

# Decide the winner
if computer == you:
    print("It's a Draw!")

elif (you == 1 and computer == 0) or \
     (you == -1 and computer == 1) or \
     (you == 0 and computer == -1):
    print("You Win!")

else:
    print("You Lose!")