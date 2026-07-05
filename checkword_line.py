def check_line():
    
    line1 =1
    with open("demo.text","r")as f:
        while True:
            data =f.readline()# f.readline ki khas batt hoti hai ki vo har call pr agli hi line read kerta hai
            newdata =data.find("learning")
            if(newdata!= -1):
                print("word lerarning is  found in  line1 =" ,line1)
                break
            line1+=1
check_line()