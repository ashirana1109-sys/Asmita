class student:
    # constructor
    def __init__(self):
        print("hello")

# object
s1=student()


# with parameters
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

s1=student("Asmita",90)
s2=student("Ashi",34)
print(s1.name ,s1.marks)
print(s2.name ,s2.marks)
