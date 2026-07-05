#mini project: dice roller
import random
dice_num =range(1,7)
six_count =0
while True:
    commingnum =random.choice(dice_num)
    if(commingnum == 6):
        if(six_count==3):
            print("you lost your extra chance with parent chal  and total score of this turn is zero")
            break
        print(" comming number is:6")
        print("dice rolling___continue___ ")
        six_count += 1 
    elif((commingnum>1) and commingnum<6):
        print("your number is  comming",commingnum,"so are not elligible for second turn","__game over__")
        break
    