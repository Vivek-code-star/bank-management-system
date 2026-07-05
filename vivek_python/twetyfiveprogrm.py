def fact(a):
    fact1 =1
    for i in range(1,a+1):
        fact1 =fact1*i
    print(fact1)

n =int(input("enter number:"))
fact(n)