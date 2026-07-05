#code for printing sum of first n natural number
def sum(a):
    sum1 =0
    for i in range(1,a+1):
        sum1 =sum1+i
    print(sum1)
n = int(input("enter no="))
sum(n)