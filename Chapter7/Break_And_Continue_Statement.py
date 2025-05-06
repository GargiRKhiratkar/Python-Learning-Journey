'''The break statement in Python is a control flow statement that terminates the loop it is in (either a for or while loop) and transfers control to the statement immediately following the loop. It is used to exit a loop prematurely when a specific condition is met. If the break statement is inside nested loops, the break will terminate the innermost loop. '''

#Break is used to come out of the loop when encountered. It instricts the program to - exit the loop now.


for i in range(0,80):
    if i==4:
        break #Exit the loop right now!!
    print(i)

for u in range(0,80):
    if u==74:
        continue #Escape this iteration.
    print(u)


#Continue is used to stop the current iteration of the loop and continue with the next one. It instructs to "Skip this Iteration".

