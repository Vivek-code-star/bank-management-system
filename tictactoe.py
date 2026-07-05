import random
wins =[{1,2,3},{4,5,6},{7,8,9},{1,4,7},{2,5,8},{3,6,9},{1,5,9},{3,5,7}]
availble = {1,2,3,4,5,6,7,8,9}
set1  = set()
set2 = set()
for i in range(1,10):
    if(i%2==0):
        a = int(input("enter your choice:"))
        availble.remove(a)
        set1.add(a)
    else:
        b =random.choice(list(availble))
        availble.remove(b)
        set2.add(b)
        print(b)
    if(len(set2)==3 or len(set1)==3):
        if set2 in wins:
            print("computer win")
            break
        if set1 in wins:
            print("you win")
            break   
    if(len(set2)==4 or len(set1)==4):    
        for j in wins:
            if j.issubset(set2):
                print("computer win")
                break
            if j.issubset(set1):
                print("you win")
                break
            else:
                print("match draw")
                break       
    