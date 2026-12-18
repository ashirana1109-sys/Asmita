class animal:
    def sound(self):
        print("animal makes sound")

class dog(animal):
    def sound(self):
        print("dog barks")

class cat(animal):
    def sound(self):
        print("cat meows")

d=dog()
d.sound()
c=cat()
c.sound()




