#  The `random` module in Python is used to generate random numbers or randomly select items.

import random
die_1 = random.randint(1,6)
die_2 = random.randint(1,6)
print(f"You rolled a die {die_1} & {die_2}, your total is: {die_1 + die_2} ")





'''
True is the condition
Since True always remains true, the loop keeps running
exit() forcefully ends the program when a player wins
'''


players = ["Player 1", "Player 2", "Player 3", "Player 4"]
scores = [0, 0, 0, 0]

print("🎲 Dice Battle Game 🎲")
print("First player to reach 50 points wins!\n")

while True:

    for i in range(4):

        print(f"\n👉 {players[i]}'s TURN")
        choice = input("Press Enter to roll the dice... ")

        die_1 = random.randint(1, 6)
        die_2 = random.randint(1, 6)

        total = die_1 + die_2
        scores[i] += total

        print(f"🎲 You rolled: {die_1} and {die_2}")
        print(f"✨ Total this round: {total}")
        print(f"🏆 Overall Score: {scores[i]}")

        if scores[i] >= 50:
            print(f"\n🎉 {players[i]} WINS THE GAME WITH {scores[i]} POINTS! 🎉")
            exit()