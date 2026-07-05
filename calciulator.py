#calculator genrarator
num1 =int(input("enter number ="))
num2 = int(input("enter second number="))
class Calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def sum(self):
        return (self.a+self.b)#you can write calc.a and calc.b 
    def mul(self):
        return (self.a*self.b)
    def sub(self):
        return (self.a-self.b)
    def division(self):
        if(self.b==0):
            print("not valid")
        else:
            return (self.a/self.b)
calc = Calculator(num1,num2)
Sum =calc.sum()
print(Sum)
Sub =calc.sub()
print(Sub)
Mul =calc.mul()
print(Mul)
Divi =calc.division()
print(Divi)
    

            
        
        