tup =(5, 7, 8, 35 ,6 ,72, "vivek" ,"kumar", "rajat", "sunnydeol","vivekobroi")
i =0
n =6
while(i<len(tup)):
    if(tup[i]==n):
        i+=1
        continue
    print(tup[i])
    i+=1
i=0
n="vivek"    
while(i<len(tup)):
    if(tup[i]!=n):
         print(tup[i])
    i+=1