# password generator 

import random
import string


print("password gernerator")

length=int(input("enter a password length"))
charchters=(
    string.ascii_letters
    + string.digits
    +string.punctuation
)    

password=""
for i in range(length):
    password=password+random.choice(charchters)


print("your password is :",password)