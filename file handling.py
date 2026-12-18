file=open("abc.txt","r")
content=file.read()
print(content)
file.close


file=open("abc.txt","r")
line1=file.readline()
line2=file.readline()
print(line1)
print(line2)


file=open("abc.txt","r")
content=file.readlines()
print(content)
file.close()


file=open("abc.txt","w")
file.write("bye Asmita")
file.close()


file=open("abc.txt","w")
file.writelines(["hello\n","bye ashi\n","goodbye\n"])
file.close()


file=open("abc.txt","a")
file.write("have a nice day")
file.close()


with open("abc.txt","a") as f:
    f.write("ashi")


with open("abc.txt","r") as f:
    a=f.read()
    print(a)    


