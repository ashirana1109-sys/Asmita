# if

a=20
if(a>=10):
    print("yes")


# if else

a=5
if(a<=10):
    print("yes")
else:
    print("no")


# ladder if

a=int(input("enter a number"))
if(a==1):
    print("yes it is 1")
elif(a==2):
    print("yes it is 2")
else:
    print("it is neither 1 or 2")


# nested if

a=int(input("enter a number"))
if(a>0):
 if(a%2==0):
    print("even")
 else:
    print("odd")
else:
 print("you entered a -ve number")


# common example

username=input("enter username")
password=input("enter password")


if (username=="Asmita" and password=="ashi123"):
    print("login successfully")
elif(username!="Asmita" and password!="ashi23"):
    print("both in valid")
else:
    if username!="Asmita":
        print("invalid username")
    else:
        print("invalid password")