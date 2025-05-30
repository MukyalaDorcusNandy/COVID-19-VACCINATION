#submit ur work on github for method overriding, method overloading 
# MRO is method resolution order i want two real word example on the above

#Methodoverriding
#Occurs when a subclass overrides a method fom the superclass
#same method name, signature and the sub class can change the behavior of a method
#The method in the subclass should have the same name, signature, and parameters as the one in the superclass.

class Parent:
    def greet(self):
      print("Hello darling ,goodmorning")
      


class Child(Parent):
     def greet(self):
         print('hello mum, morning')
         
child = Child()
child.greet()

#methodoverloading
#Occurs when multiple methods in the same class have the same name but different parameters (number, type, or order).

from functools import singledispatchmethod

class Processor:
    @singledispatchmethod
    def process(self, arg):
        print(f"Processing something: {arg}")

    @process.register
    def _(self, arg: int):
        print(f"Processing an integer: {arg}")

    @process.register
    def _(self, arg: str):
        print(f"Processing a string: {arg}")

p = Processor()
p.process(10)      # Processing an integer: 10
p.process("Hi")    # Processing a string: Hi
p.process(3.14)    # Processing something: 3.14

# MRO (Method Resolution Order):
#It determines the order in which base classes are searched when executing a method. 
#It’s especially relevant in multiple inheritance scenarios.

class A:
    def greet(self):
        print("Hello from A")

class B(A):
    def greet(self):
        print("Hello from B")

class C(A):
    def greet(self):
        print("Hello from C")

class D(B, C):
    pass

d = D()
d.greet()  # Outputs: Hello from B

print(D.mro())
