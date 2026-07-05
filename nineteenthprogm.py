list =[1,4,9,16,25,36,49,64,81,100]
n =0
index =0
while(index<len(list)):
    if(list[index]==1):
        print(list[index])
        n+=1
    print(list[index]+(2*n+1))
    index =index+1
    n+=1
    
