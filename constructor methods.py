class student:
# constructor
    def _init_(self,name):
        self.name=name

# method
    @classmethod
    def greet(cls):
        print("hello",self.name)

# object
s1=student("vishal")
s1.greet()



class student:
    school="sarkari schhol"

    def __init__(self,name,id):
        self.name=name
        self.id=id


    @classmethod
    def show_school(cls):
        print(cls.school)
        print()

    def show_all_details(self):
        print(self.name)
        print(self.id)
        print(self.school)

        
s1=student("Asmita",1)
s1.show_all_details()
s1.show_school()

s2=student("Ashi",2)
s2.show_all_details()
s2.show_school()




class student:
    school="abc school"
    def __init__(self,name):
        self.name=name

s1=student("Asmita")
s1.school="sarkari"
print(s1.name)
print(s1.school)

s2=student("Ashi")
print(s2.name)
print(s2.school)




class student:
    def __init__(self,name,marks,school):
        self.name=name
        self.marks=marks
        self.school=school

    def change_school(self,new_school):
        self.school=new_school

s1=student("vishal",33,"abc")
s2=student("abc",67,"new era")
s1.change_school("sarkari school")

print(s1.name,s1.school)
print(s2.name,s2.school)