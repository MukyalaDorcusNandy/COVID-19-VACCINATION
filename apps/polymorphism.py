#polymorphism

#to allow objects of different classes to b treated as objects of a common super class
#the same method name can behave differently depending on the object

#example
class Bird:
    def fly(self):
        print('Birds flies in the sky')
        
class Eagle(Bird):
    def fly(self):
        print('flies at high altitude')
        
class Sparrow(Bird):
    def fly(self):
        print('Sparrow flies at low altitude')
        
#how we use polymorphism
def flight_test(bird):
    bird.fly()# run respective class method with based on an object
    
#create objects
eagle = Eagle()
sparrow = Sparrow()

#call the flight test method with different objects
flight_test(eagle)
flight_test(sparrow)

