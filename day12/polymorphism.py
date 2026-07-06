# Polymorphism: poly: multiple, morph: form
# different class have same method name
# functionality depends on the object it is called

a=1
b=10

x="hello"
y="world"

print(a.__add__(b))
print(x.__add__(y))

class Dog:
    def move(self):
        print("Dog move using legs")
        
class Bird:
    def move(self):
        print("Bird move using wings")
        
class Fish():
    def move(self):
        print("Fish move using fins")
        
d1=Dog()
b1=Bird()
f1=Fish()

d1.move()
b1.move()
f1.move()