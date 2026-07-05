#password genrator mini project  
import random
Str ="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
num ="123456780"
spec_ch ="!@#$%^&*"
all_ch =Str + num + spec_ch
length =int(input("enter length of password:"))
password =""
for i in range(length):
    password =password +random.choice(all_ch)
print("your password is:",password)