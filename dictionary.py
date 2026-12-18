student={
    "fame":"vishal",
    "name":"sharma",
    "age":15,
    "class":1
}
print(student)

# methods 

print(student.keys())
print(student.values())
print(student.get("fame"))
print(student.items())
new_item={
    "city":"hp"
}
student.update(new_item)
print(student)

# loop in dic

for key,val in student.items():
    print(key,val)





