# without super keyword

class parent:
    def show(self):
        print("parent constructor")
class child(parent):
    def show(self):
        parent.show(self)   # direct call
c=child()
c.show()   


# with super keyword

class parent:
    def show(self):
        print("parent method")
class child(parent):
    def show(self):
        super().show()
c=child()
c.show()


# constructor with super keyword

# 1. problem without super

class parent:
    def __init__(self):
        print("parent constructor")
class child(parent):
    def __init__(self):
        super().__init__()
        print("child constructor") 
c=child()      


# 2. passing parameters with super keyword

class parent:
    def __init__(self,name):
        self.name=name
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
c=child("Asmita",20)
print(c.name)
print(c.age)


class parent:
    def __init__(self):
        print("parent property")
class child(parent):
    def __init__(self):
        super().__init__()
        print("child car") 
c=child()  


class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
class developer(employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language=language
dev=developer("Asmita",50000,"python")
print(dev.name)
print(dev.salary)
print(dev.language)                    
        