#we deal with methods
#carry parameters
#methods are called
#methodoverloading, we have two or more methods with the same name but having different parameters
#like c++, support method overloading by default which is not the case with python

def sum(w,r):
    s = w + r
  
    print(s)
sum(1,3)
sum(40,8)

#products
def product(a, b):
    return a*b

def product(a, b,c):
    return a*b*c

#print(product(2,3))
print(product(3,5,6))

#sums
def sum(y,x):
    s = y + x
    print('sum of two numbers:', s)


def sum(y,x,v):
    s = y + x + v
    print('sum of three numbers:', s)
    
sum(4,5)
sum(1,2,3)
 
