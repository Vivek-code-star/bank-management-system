def sum(n):
    if(n==0):
        return 0
    return (n + sum(n-1))
sum2 =sum(5)
print(sum2)

