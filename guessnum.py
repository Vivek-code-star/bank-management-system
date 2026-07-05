#guessnumber mini  project
import random
secretnum =random.randint(1,100)
while True:
    guess =int(input("enter your guessing number:"))
    if(guess == secretnum):
        print("guessnumber___successfull___ ")
        break
    elif(guess>secretnum):
        print("the num you guessed is too large")
    elif(guess < secretnum):
        print("the no you gueesd is too low")


