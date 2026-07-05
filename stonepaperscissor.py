#rock paper scissor game{project}
#core concept is (rock>paper(rock is completely covered) , peper<scissor(sccissor wiil cut the paper) , rock>sccissor(rock can 
import random
words= ["Rock","Paper","Scissor"]
while True:
    your_choice =input("enter your choice(Rock,Paper,Scissor) :")
    your_choice = your_choice.capitalize()
    comp_choice =random.choice(words)
    comp_choice = comp_choice.capitalize()
    #core concept is (rock>paper(rock is completely covered) , peper<scissor(sccissor wiil cut the paper) , rock>sccissor(rock can break))
    if(your_choice == "Paper"):
        if(comp_choice == "Scissor"):
             print("you lost and try for next turn", "here","your choice is",your_choice ,"and computer choice is" ,comp_choice)
        elif(comp_choice == "Rock"):    
            print("congrats ! you won____success","your choice is :",your_choice,"but computer choice is :",comp_choice)
            break
    if(your_choice == "Rock"):
        if(comp_choice == "Scissor"):
            print("congrats ! you won____success","your choice is :",your_choice,"but computer choice is :",comp_choice)
            break
        elif(comp_choice == "Paper"):
            print("you lost and try for next turn", "here","your choice is",your_choice ,"and computer choice is" ,comp_choice)
    if(your_choice == "Scissor"):
        if(comp_choice == "Paper"):
            print("congrats ! you won____success","your choice is :",your_choice,"but computer choice is :",comp_choice)
            break
        elif(comp_choice == "Rock"):
            print("you lost and try for next turn", "here","your choice is",your_choice ,"and computer choice is" ,comp_choice)
    if(your_choice == comp_choice):
        print("match is tie(draw)")
        