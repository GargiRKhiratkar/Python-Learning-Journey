

import time

start = time.time()
print(start)
end = time.time()
print(end)
print(f"{end - start} is elapsed!")


start = time.time()
time.sleep(2)
# time.sleep() is used to pause/delay the program execution for a specified number of seconds.
end = time.time()
print(f"{end - start} is elapsed!")


'''
REAL LIFE USE CASES OF TIME.SLEEP(): 
countdown timers, game effects, animations, delaying outputs
'''

#EXAMPLE 1: LOADING EFFECTS IN GAMES - Creates realistic delay instead of instant output.

import time
print("Loading.... ")
time.sleep(5)
print("Game Started!")


#EXAMPLE 2: OTP/RETRY SYSTEMS - Apss wait for allowing another OTP request.

print("Please wait before requesting again..")
time.sleep(25)


#EXAMPLE 3: COUNTDOWN TIMERS

import time
for i in range(5, 0, -1):
    print(i)
    time.sleep(1)

print("Blast off!")


#EXAMPLE 4: WEB SCRAPPING - Websites may block you if requests are too fast.
#Adds delay between requests like a polite internet citizen.

time.sleep(2)


#EXAMPLE 5: CHATBOTS/ TYPING SIMULATION - Makes bots feel human.

print("Bot is typing.... ")
time.sleep(2.5)
print("Hello!")


#EXAMPLE 6: TRAFFIC LIGHT SIMULATION

print("Red Light - Please Stop!")
time.sleep(35)
print("Green Light - You Can Go!")


#EXAMPLE 7: AUTOMATIC SYSTEMS/ IOT - Used in security Systems, Robots, Sensors, Smart Devices to wait before next action.
# time.sleep() is used whenever a program needs to pause before continuing execution.