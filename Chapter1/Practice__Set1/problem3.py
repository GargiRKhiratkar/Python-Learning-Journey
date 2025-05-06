#Question - Install an external module and use it to perform an operation of your interest.
#This is an external module, which I've installed first and then imported

import pyttsx3
engine = pyttsx3.init()
engine.say("Hey! How was your day?")
engine.runAndWait()