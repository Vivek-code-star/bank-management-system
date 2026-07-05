"""dict={"name":"vivek",
      "marks":[98,89,90],
      "sum" : {
          "physics":98,
          "chemistry":98,
          "math":98
      }
    }  
print(dict["sum"]["physics"])"""
dict = {
"a" : "what type of language is python?",
"b" :"which function is used to display output on scrren?",
"c" : "which function is used to take input from user?",
"d" : "Are lists written using square bracket",
"e" : "which bracket is used to creat tupple?",
"f" : "which symbol is used to separate key and value in dictionary?",
"g" : "how many types of loop are there in python",
"h" : "whatis the file extention of python file?",
"i" : "which data type has the value true an false?",
"j" : "what is the output of (5+3)?"
}
keys = list(dict.keys())
x = 1
score = 0
p =0
Value = ["enterpreted","print","input","yes","curley bracket",":","two",".py","boolean","8"]
while p<len(keys):
    print(x,".",dict[keys[p]])
    ans = input("write your ans_____").lower()
    if(ans==Value[p]):
        print("your ans is correct")
        score +=1
        p +=1
        x +=1
    else:
        print(" your answeer is wrong")
        p+=1
        x+=1
    
print("your total score is :",score,"out of 10")