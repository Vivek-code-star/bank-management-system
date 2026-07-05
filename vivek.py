f =open("vivek.txt","r")
data = f.read()
data_replace =data.replace("python","java")
f =open("vivek.txt","w")
f.write(data_replace)
os.remove("vivek.txt")


