#object-oriented programming (oop)

#class, and objects, mtdss, variables
# object is an instance of a class
#class blueprint for creating objects

#key principles in oop
#inheritance
#polymorphism
#method overloading and method overriding
#Abstractions
#Encapsulation

#inheritance

#example one

#super class/parent class/base class

class Animal:
    def speak(self):
        print('Animal makes sound')
        
# child/subclass/derived class
class Cat(Animal):
    def sound(self):
        print('Cat makes sound moew')
        
#create an object of a cat
cat1 = Cat()

#calling the inherited method
cat1.speak()

#call child method
cat1.sound()

#self referring to instance of a class


#constructor functions in python
#use special method called _init_ 

# its just an initialiser for setting up objects and attributes


