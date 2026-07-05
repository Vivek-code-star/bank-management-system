def clculate_sum(n,ans):
    if(n==0):
        print(ans)
        return
    clculate_sum(n-1,n+ans)
clculate_sum(6,0)
