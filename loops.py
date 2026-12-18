# while

i=1
while(i<=5):
    print(i)
    i+=1


# reverse

i=5
while(i>=1):
    print(i)
    i-=1


# for loop

full_name="Asmita Rana"
for name in full_name:
    print(name)


fullname="Asmita Rana"
count=0
for abc in fullname:
    if abc<="a":
        count+=1
        print(count)


# for loop reverse

for i in range(5, 0, -1):
    print(i)


# with string

name = "Python"

for char in name:
    print(char)   


# for loop se string reverse

name = "Python"

for i in range(len(name) - 1, -1, -1):
    print(name[i])                 
            
