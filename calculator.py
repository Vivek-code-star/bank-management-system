#calculator genrarator
a =int(input("enter number ="))
b =int(input("enter second number="))
class Calculator:
    def __init__(self ,sum, subtraction, multiplication, divission):
        self.sum = sum
        self.subtraction = subtraction
        self.multiplication = multiplication
        self.divission = divission
calc = Calculator(a+b,a-b,a*b,a/b)
print(calc.sum)
print(calc.subtraction)
print(calc.multiplication)
print(int(calc.divission))            
        
        