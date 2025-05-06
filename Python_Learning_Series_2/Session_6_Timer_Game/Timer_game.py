#Press ENTER  to start a and stop  the timer
# Try to stop timer at target # SECONDS
#Target should be random, 2-5 seconds
# Play 3 games in a row with the same #SECONDS


#IF USER PRESSES ENTER THEN ONLY START THE GAME OTHERWISE THROW
# AN ERROR SAYING & REQUESTING TO PRESS ENTER TO START THE GAME

import random
import time
target = random.randint(2,5)
user_input = input("Press ENTER to start the game: ")
if user_input == "":
    print(f"Target for all 3 rounds: {target} seconds")

    #3 ROUNDS
    for round_no in range(1,4):
        print(f"f\n===== {round_no} =====")
        input("Press ENTER to START the Timer.. ")
        start_time = time.time()
        input("Press ENTER to STOP the Timer.. ")
        end_time = time.time()
        total_time = round(end_time - start_time, 2)
        difference = abs(end_time - start_time)

        if  total_time > 5:
            print("You Crossed 5 seconds, You Lose this round..! ")
        else:
            print(" \n Yayyyy!! You Won..!! ")
            print(f"\n You stopped at {total_time} seconds")
            print(f" Difference from target: {round(difference, 2)} seconds")




else:
    print(" ERROR: Please press ENTER to start the game!! ")


