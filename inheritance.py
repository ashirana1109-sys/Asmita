class parent:
    def show(self):
        print("this is parent class")
class child(parent):
    def display(self):
        print("this is child class")
obj=child()
obj.show()
obj.display()        


# single inheritance

class parent:
    def car(self):
        print("thid is parent car")
class child(parent):
    def bike(self):
        print("this is child bike")
obj=child()
obj.car()
obj.bike()


# multiple inheritance

class father:
    def car(self):
        print("this is father car")
class mother:
    def property(self):
        print("this is mother property")
class child(father,mother):
    def bike(self):
        print("this is child bike")
obj=child()
obj.car()
obj.property()                        
obj.bike()     


# multilevel inheritance

class grandfather:
    def property(self):
        print("this is garndfather prperty")

class father(grandfather):
    def car(self):
        print("this is father car")

class child(father):
    def bike(self):
        print("this is child bike")

obj=child()
obj.property()
obj.car()
obj.car()



class person:
    def info(self):
        print("i am a person")

class student(person):
    def study(self):
        print("i study")

class collegestudent(student):
    def college(self):
        print("i go to college")

class job(collegestudent):
    def it_job(self):
        print("i go to daily office")

obj=job()
obj.info()
obj.study()
obj.college()
obj.it_job()


# heirarchical

class parent:
    def property(self):
        print("this is parent property")


class child1(parent):
    def car(self):
        print("this is child1 car")

class child2(parent):
    def bike(self):
        print("this is child2 car")

class child3(parent):
    def bussiness(self):
        print("they own bussiness")

c1=child1()
c1.property()
c1.car()

c2=child2()
c2.property()
c2.bike()

c3=child3()
c3.property()
c3.bussiness()