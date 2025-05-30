#FATHER mother skills

class Father:
    def skills(self):
        print('coding, fishing')
        
class Mother:
    def skills(self):
        print('cooking, cleaning')
        
class Child(Father, Mother):
     #pass
     #0verriding 
    def skills(self):
        Father.skills(self)
        Mother.skills(self)
 
#create another object
c = Child()
c.skills()

#it called the method resolution order which decides to execute incase of a conflict
#



class Engine:
    def start(self):
        print("Engine started")

class Radio:
    def play_music(self):
        print("Playing music")

class Car(Engine, Radio):
    pass

my_car = Car()
my_car.start()       
my_car.play_music()
