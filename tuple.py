tup=(10,20,30,40,50,10,20)
tup[0]=100
print(type(tup))
print(tup[0:4])
print(len(tup))

# loop in tuple
 
sum=0
for val in tup:
    sum=sum+val
    sum+=val
print(sum)


# methods 

print(tup.index(20))
print(tup.count(20))


