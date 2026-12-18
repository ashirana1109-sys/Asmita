from abc import ABC,abstractmethod

class shape(ABC):
    @abstractmethod
    def area(self):
        print("area of shapes")

class circle(shape):
    def __init__(self,r):
        self.r=r

    def area(self):
        return 3.14 *self.r*self.r

class rectangle(shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b

c= circle(5)
r=rectangle(12,10)
print(c.area())
print(r.area())
