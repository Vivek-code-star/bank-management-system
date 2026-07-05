class Bank_acc:
    def __init__(self,name,acc_no,acc_balanc):
        self.name = name
        self.acc_no = acc_no
        self.acc_balanc = acc_balanc
    def creat_acc(self):
        Name = self.name
        Acc_no = self.acc_no
        Acc_balanc = self.acc_balanc
    def check_balanc(self):
        print(self.acc_balanc)
    def acc_detail(self):
        Name = self.name
        Acc_no = self.acc_no
        Acc_balanc = self.acc_balanc
        print(Name,Acc_no,Acc_balanc)
    def withdraw(self):
        x = int(input("enter ammount whatever you wnt to withdraw:"))
        if x < self.acc_balanc:
            self.acc_balanc -=x
            return self.acc_balanc
        else :
            print("insufficient balance")
    def deposit(self):         #agr ak hi object hota to construter ke badd jitne bhi method hai usmein self ki jagah s1 bhi likh sakte hai
        y = int(input("enter amount whatever you want to deposit:"))
        self.acc_balanc += y
        return self.acc_balanc
p = 1       
s1 = Bank_acc("vivek kumar",43216554045,50000)   #constructer ke time object bana nahui ho isliye self se access kerte hai ta hai costruter se sare naye object mein information aa jati ahi vatriable ban ban er jo banate hai usi mein stire rahte hai
menu = [s1.acc_detail, s1.check_balanc, s1.withdraw, s1.deposit]
for i in range(0,4):
    print(p,".",menu[i].__name__)
    p +=1
choice = input("enter your choice:....").lower()
while True :
    if(choice == "acc_detail"):
        s1.acc_detail()
        break
    if(choice == "check_balanc"):
        s1.check_balanc()
        break
    if(choice == "withdraw"):
        print("your rest account balanc",s1.withdraw())
        break
    if(choice == "deposit"):
        print("now your balanc",s1.deposit())
        break
    


 