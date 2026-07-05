#hangmann minimproject# day 14#4
import random
word = ["vivek" ,"abhishek","ayush","alok","prakhar","sunny","yash"] 
a =random.choice(word)
guess_letter = []
attempt = 8
while attempt>0:
    display = ""
    for letter in a:
        if letter in guess_letter:#cocept ismein agr koi leter guess kiya vo wrong hua to  vo apke aattemt ko less karega lekin agr same fir guess kiya galti se to bhul maan li jaye ab ye tumara attempt kam nahi karega
            display += letter 
        else:
            display += "_"
    print("the word have letter sppaces :",display)
    
    if(display == a):
        print("you got success")
        break
    
    guess = input("enter letter :").lower()
    if guess in guess_letter:
        print("you alresdy guess this letter")
        continue
    guess_letter.append(guess)
    if guess in a:
        print("you guessed correct letter") 
    else:
        print("you guessed wrong letter")
        attempt -= 1
    if(attempt == 0):
        print("game is over")  

    